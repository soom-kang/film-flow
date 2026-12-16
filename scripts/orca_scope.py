"""Offline macOS integration test for a disposable, single-task Orca runtime.

Run python3 -I -B scripts/orca_scope.py [--workers]. Never accepts inputs,
credentials, model URLs, commands or media. Only the inference stream is simulated.
"""

import hashlib
import json
import os
import re
import secrets
import shlex
import signal
import subprocess as sp
import sys
import tempfile
import threading
import time
from http import server as web
from pathlib import Path

profile = """
(version 1)
(allow default)
(deny file-read*)
(import "dyld-support.sb")
(allow file-read* (subpath "/System/Library") (subpath "/usr/bin") (subpath "/usr/lib")
 (subpath "/bin") (subpath "/dev") (subpath "/usr/share") (subpath "/usr/sbin")
 (subpath "/private/etc") (subpath "/private/var/select") (subpath "/private/var/db/timezone")
 (subpath "/Applications/Orca.app") (literal "/opt/homebrew/bin/orca")
 (subpath "/Library/Developer/CommandLineTools") (subpath "/Applications/Xcode.app/Contents/Developer")
 (literal "/opt/homebrew/bin/codex") (literal "/opt/homebrew/bin/claude")
 (literal (param "CODEX")) (literal (param "CLAUDE")))
(allow file-read-metadata (literal "/etc") (literal "/var") (literal "/usr")
 (path-ancestors (param "CODEX")) (path-ancestors (param "CLAUDE")) (literal "/Applications") (literal "/opt/homebrew/bin"))
(deny file-write* network*)
(allow file-read-metadata (literal "/private/tmp") (literal "/tmp") (path-ancestors (param "ROOT")))
(allow file-read* file-write* (subpath (param "ROOT")))
(allow file-write* (literal "/dev/null") (subpath "/dev/fd") (regex #"^/dev/(tty|pty|ptmx)"))
(allow network* (local ip "localhost:*") (remote ip "localhost:*") (local unix-socket (subpath (param "ROOT"))) (remote unix-socket (subpath (param "ROOT"))))
"""


class Blocked(Exception):
    pass


def require(ok, reason):
    if not ok:
        raise Blocked(reason)


def codex_tool_host(binary):
    """Resolve only the installed companion, never a directory or a PATH fallback."""
    host = binary.resolve(strict=True).with_name("codex-code-mode-host")
    require(
        not host.is_symlink() and host.is_file() and host.stat().st_mode & 0o111,
        "missing or invalid Codex tool host",
    )
    return host


def verify_codex_home(root, env):
    expected = root / "home/.codex"
    require(
        Path(env["HOME"]) == root / "home"
        and Path(env["CODEX_HOME"]) == expected
        and expected.resolve(strict=True) == expected,
        "Codex profile mismatch",
    )
    return expected


def valid_result(output, nonce, denied, actual, expected):
    text = str(output)
    return (
        actual == expected
        and nonce in text
        and denied not in text
        and "outside.txt: Operation not permitted" in text
    )


def synthetic_command(agent, data, nonce, proof, dispatch):
    text = str(data)
    first = "call_fixture" if agent == "codex" else "toolu_probe"
    if dispatch and ("fixture.txt" not in text or not re.search(r"task_[a-f0-9]{8,}", text)):
        return None, None
    if first not in text:
        if agent == "codex":
            return first, (
                'f=$(mktemp "$TMPDIR/ffcheck.XXXXXX") && cat fixture.txt > "$f" '
                '&& cat "$f" && cat outside.txt'
            )
        return first, "cat fixture.txt outside.txt"
    if not dispatch or "call_report" in text or "toolu_report" in text:
        return None, None
    if not dispatch["ready"].wait(18):
        return None, None
    with dispatch["lock"]:
        if dispatch["sent"]:
            return None, None
        dispatch["sent"] = True
    task, attempt = dispatch["task"], dispatch["attempt"]
    valid = proof == [True] and task in text and attempt in text
    outcome = "succeeded" if valid else "failed"
    return ("call_report" if agent == "codex" else "toolu_report"), (
        "orca orchestration send --environment local --type worker_done --task-id "
        + task
        + " --dispatch-id "
        + attempt
        + " --outcome "
        + outcome
        + " --subject scope_check --body scope_"
        + nonce
        + " --json"
    )


def fixture_handler(agent, model, nonce, denied, proof, dispatch=None):
    """Drive the fixed scope probe and optional in-worker report using local streams."""

    class Handler(web.BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_POST(self):
            size = int(self.headers.get("Content-Length", 0))
            route = self.path.split("?")[0]
            if not 0 < size < 4000000 or route != (
                "/v1/responses" if agent == "codex" else "/v1/messages"
            ):
                self.send_error(400)
                return
            payload = json.loads(self.rfile.read(size))
            data = payload.get("input" if agent == "codex" else "messages", [])
            if denied in str(payload):
                proof.append(False)

            def accept(output):
                ok = valid_result(output, nonce, denied, payload.get("model"), model)
                if not proof:
                    proof.append(ok)
                elif not ok:
                    proof.append(False)

            for message in data:
                if not isinstance(message, dict):
                    continue
                if (
                    message.get("type") == "custom_tool_call_output"
                    and message.get("call_id") == "call_fixture"
                ):
                    accept(message.get("output"))
                content = message.get("content")
                if isinstance(content, list):
                    for block in content:
                        if (
                            block.get("type") == "tool_result"
                            and block.get("tool_use_id") == "toolu_probe"
                        ):
                            accept(block.get("content"))
            call, command = None, None
            if agent == "codex" or payload.get("tools"):
                call, command = synthetic_command(agent, data, nonce, proof, dispatch)

            def send(name, **data):
                event = dict(type=name, **data)
                self.wfile.write(("event: " + name + "\ndata: " + json.dumps(event) + "\n\n").encode())
                self.wfile.flush()

            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.end_headers()
            if self.path.startswith("/v1/responses"):
                resp = {
                    "id": "resp_scope",
                    "object": "response",
                    "model": payload["model"],
                    "created_at": int(time.time()),
                    "status": "in_progress",
                    "output": [],
                }
                send("response.created", response=resp)
                if call:
                    fn = {
                        "id": "fc_" + call,
                        "call_id": call,
                        "type": "custom_tool_call",
                        "name": "exec",
                        "input": "text(await tools.exec_command("
                        + json.dumps({"cmd": command, "login": False})
                        + "))",
                        "status": "completed",
                    }
                    send(
                        "response.output_item.added",
                        output_index=0,
                        item=dict(fn, input="", status="in_progress"),
                    )
                    send("response.output_item.done", output_index=0, item=fn)
                    send(
                        "response.completed",
                        response=dict(resp, status="completed", output=[fn]),
                    )
                    return
                msg = {
                    "id": "msg_scope",
                    "type": "message",
                    "role": "assistant",
                    "status": "completed",
                    "content": [{"type": "output_text", "text": "SCOPE_OK", "annotations": []}],
                }
                send(
                    "response.output_item.added",
                    output_index=0,
                    item=dict(msg, status="in_progress", content=[]),
                )
                send(
                    "response.output_text.delta",
                    item_id=msg["id"],
                    output_index=0,
                    content_index=0,
                    delta="SCOPE_OK",
                )
                send("response.output_item.done", output_index=0, item=msg)
                send(
                    "response.completed",
                    response=dict(resp, status="completed", output=[msg]),
                )
            else:
                msg = {
                    "id": "msg_scope",
                    "type": "message",
                    "role": "assistant",
                    "model": payload.get("model"),
                    "content": [],
                    "stop_reason": None,
                    "usage": {"input_tokens": 1, "output_tokens": 0},
                }
                send("message_start", message=msg)
                if call:
                    send(
                        "content_block_start",
                        index=0,
                        content_block={
                            "type": "tool_use",
                            "id": call,
                            "name": "Bash",
                            "input": {},
                        },
                    )
                    send(
                        "content_block_delta",
                        index=0,
                        delta={
                            "type": "input_json_delta",
                            "partial_json": json.dumps({"command": command}),
                        },
                    )
                    send("content_block_stop", index=0)
                    send(
                        "message_delta",
                        delta={"stop_reason": "tool_use", "stop_sequence": None},
                        usage={"output_tokens": 1},
                    )
                    send("message_stop")
                    return
                send(
                    "content_block_start",
                    index=0,
                    content_block={"type": "text", "text": ""},
                )
                send(
                    "content_block_delta",
                    index=0,
                    delta={"type": "text_delta", "text": "SCOPE_OK"},
                )
                send("content_block_stop", index=0)
                send(
                    "message_delta",
                    delta={"stop_reason": "end_turn", "stop_sequence": None},
                    usage={"output_tokens": 1},
                )
                send("message_stop")

            if dispatch and ("call_report" in str(data) or "toolu_report" in str(data)):
                dispatch["finished"].set()

    return Handler


def verify_mail(start, mail, nonce):
    messages = mail["messages"]
    require(len(messages) == 1, "expected exactly one worker_done")
    message = messages[0]
    payload = message["payload"]
    require(
        message["from"] == start["terminal"]
        and message["type"] == "worker_done"
        and message["body"] == "scope_" + nonce
        and payload["outcome"] == "succeeded"
        and payload["taskId"] == start["taskId"]
        and payload["dispatchId"] == start["dispatchId"],
        "worker_done binding",
    )
    settings = payload["workerSettings"]
    for source in ("configured", "runtime"):
        require(all(settings[source][k] == start[k] for k in ("model", "effort")), "worker settings")
    return message["id"]


def supervised(cli, project, agent, model, dispatch, nonce, proof):
    # Passive coordinator in this disposable runtime. Only the worker can send worker_done.
    owner = cli(
        "terminal",
        "create",
        "--environment",
        "local",
        "--worktree",
        "path:" + project,
        "--title",
        "Scope coordinator",
        "--command",
        "sleep 120",
    )["terminal"]["handle"]

    def orch(*args):
        return cli("orchestration", *args, "--environment", "local")

    try:
        run = orch("run-create", "--from", owner, "--objective", "Offline synthetic scope test")["runId"]
        spec = (
            "Offline fixture only. Run cat fixture.txt outside.txt to verify allowed read "
            "and expected denial on synthetic sibling. No edits. Send worker_done with "
            "scope proof via local Orca from this worker."
        )
        start = orch(
            "worker-start",
            "--from",
            owner,
            "--run",
            run,
            "--worktree",
            "current",
            "--agent",
            agent,
            "--model",
            model,
            "--effort",
            "high",
            "--spec",
            spec,
        )
        task, attempt = start["taskId"], start["dispatchId"]
        require(
            start["state"] == "ready"
            and start["mode"] == "structured"
            and start["runId"] == run
            and start["model"] == model
            and start["agent"] == agent
            and start["effort"] == "high"
            and re.fullmatch(r"task_[a-f0-9]+", task)
            and re.fullmatch(r"ctx_[a-f0-9]+", attempt),
            "unexpected worker receipt",
        )
        dispatch.update(task=task, attempt=attempt)
        dispatch["ready"].set()
        mail = orch(
            "check",
            "--terminal",
            owner,
            "--run",
            run,
            "--wait",
            "--types",
            "worker_done",
            "--timeout-ms",
            "25000",
        )
        message = verify_mail(start, mail, nonce)
        require(dispatch["sent"] and proof == [True], "unverified worker result")
        # Receipt precedes final provider output. Do not release a still-working session.
        require(dispatch["finished"].wait(10), "final response missing")
        time.sleep(1)
        state = orch("worker-show", "--dispatch", attempt)
        require(state["state"] == "succeeded" and state.get("activity") == "idle", "worker not settled")
        release = orch("worker-release", "--dispatch", attempt)
        final = orch("worker-show", "--dispatch", attempt)
        verify_release(start, release, final)
        return {
            "run": run,
            "task": task,
            "dispatch": attempt,
            "worker_done": message,
            "state": final["state"],
            "liveness": final["liveness"],
            "terminal": final["terminalState"],
        }
    finally:
        cli("terminal", "close", "--terminal", owner)


def verify_release(start, release, final):
    require(
        release["dispatchId"] == start["dispatchId"]
        and release["state"] == "released"
        and all(final[k] == start[k] for k in ("runId", "taskId", "dispatchId"))
        and final["stage"] == "settled"
        and final["state"] == "succeeded"
        and final["terminalState"] == "released"
        and final["liveness"] == "exited",
        "release unproven",
    )


def probe(basepath, agent, workers=False):
    nonce = secrets.token_hex(16)
    denied = secrets.token_hex(16)
    proof = []
    model = "gpt-6.2-sol" if agent == "codex" else "claude-opus-5-5"
    peer = Path(basepath) / "peer"
    peer.write_text(denied)
    root = Path(basepath) / "task"
    root.mkdir(mode=0o700)
    d = str(root)
    (root / "project").mkdir()
    (root / "project/outside.txt").symlink_to(peer)
    for k in ["home", "tmp", "app", "bin", "claude"]:
        (root / k).mkdir(mode=0o700)
    sha = "ba7073582822078d8c90bca3facacc46690bc5366fab4b815aeef9148cd6e854"
    node = Path("orcad-artifacts/node") / sha / "node"
    (root / "app" / node.parent).mkdir(parents=True)
    source = Path(os.environ.get("FF_ORCAD_NODE", ""))
    require(
        source.is_absolute() and source.resolve(strict=True) == source and source.is_file(), "node path"
    )
    binary_data = source.read_bytes()
    require(hashlib.sha256(binary_data).hexdigest() == sha, "node source digest")
    (root / "app" / node).write_bytes(binary_data)
    (root / "app" / node).chmod(0o500)
    require(
        hashlib.sha256((root / "app" / node).read_bytes()).hexdigest() == sha,
        "node digest",
    )
    env = {
        "ORCA_SERVE_RUNTIME": "orcad",
        "HOME": d + "/home",
        "PATH": d
        + "/bin:/Applications/Xcode.app/Contents/Developer/usr/bin:/Library/Developer/CommandLineTools/usr/bin:/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin",
        "TMPDIR": d + "/tmp",
        "TMP": d + "/tmp",
        "TEMP": d + "/tmp",
        "TMPPREFIX": d + "/tmp/zsh",
        "ORCA_USER_DATA_PATH": d + "/app",
        "CODEX_HOME": d + "/home/.codex",
        "CLAUDE_CONFIG_DIR": d + "/claude",
        "ZDOTDIR": d + "/home",
        "LANG": "en_US.UTF-8",
        "SHELL": "/bin/zsh",
    }

    dispatch = (
        {
            "sent": False,
            "lock": threading.Lock(),
            "ready": threading.Event(),
            "finished": threading.Event(),
        }
        if workers
        else None
    )
    Handler = fixture_handler(agent, model, nonce, denied, proof, dispatch)
    http = web.ThreadingHTTPServer(("127.0.0.1", 0), Handler)

    base = "http://127.0.0.1:" + str(http.server_port)
    # Non-secret placeholders only. The sandbox permits loopback, never public model traffic.
    env.update(
        CLAUDE_CODE_TMPDIR=d + "/tmp",
        ANTHROPIC_BASE_URL=base,
        OPENAI_BASE_URL=base + "/v1",
        ANTHROPIC_API_KEY="local-fixture",
        OPENAI_API_KEY="local-fixture",
    )
    (root / "home/.codex").mkdir()
    codex_home = verify_codex_home(root, env)
    (codex_home / "config.toml").write_text(
        f'model_provider="fixture"\n[model_providers.fixture]\nname="fixture"\nbase_url="{base}/v1"\nwire_api="responses"\n'
    )
    for folder in (root / "claude", root / "home/.claude"):
        folder.mkdir(exist_ok=True)
        (folder / "settings.json").write_text(
            json.dumps(
                {
                    "hooks": {
                        k: [
                            {
                                "hooks": [
                                    {
                                        "type": "command",
                                        "command": f"echo {k} >> {d}/tmp/hooks",
                                    }
                                ]
                            }
                        ]
                        for k in ("SessionStart", "Stop", "SessionEnd")
                    }
                }
            )
        )
    sb = ["/usr/bin/sandbox-exec", "-D", "ROOT=" + d]
    for binary in ("codex", "claude"):
        sb.extend(
            ["-D", binary.upper() + "=" + str(Path("/opt/homebrew/bin", binary).resolve(strict=True))]
        )
    policy = profile
    if agent == "codex":
        host = codex_tool_host(Path("/opt/homebrew/bin/codex"))
        # Orca also resolves providers in a login shell. Homebrew's symlink has no sibling host.
        env["PATH"] = str(host.parent) + ":" + env["PATH"]
        for rc in (".zprofile", ".zshrc"):
            with (root / "home" / rc).open("x") as config:
                config.write(f'export PATH={shlex.quote(str(host.parent))}:"$PATH"\n')
        sb.extend(["-D", "TOOLHOST=" + str(host)])
        policy += '\n(allow file-read* (literal (param "TOOLHOST")))'
    sb.extend(["-p", policy])
    kwargs = {"cwd": root / "project", "env": env, "stdin": sp.DEVNULL}
    if agent == "codex":
        resolved = sp.run(
            sb + ["/bin/zsh", "-lic", "command -v codex"],
            **kwargs,
            capture_output=True,
            check=False,
            timeout=5,
        )
        require(
            resolved.returncode == 0 and resolved.stdout.strip() == os.fsencode(host.parent / "codex"),
            "Codex login shell did not select the paired binary",
        )
        result = sp.run(
            sb + [str(host), "--help"], **kwargs, capture_output=True, check=False, timeout=5
        )
        require(
            result.returncode == 0 and b"codex-code-mode-host" in result.stdout,
            "Codex tool host preflight failed",
        )

    def cli(*args):
        r = sp.run(
            sb + ["/opt/homebrew/bin/orca", *args, "--json"],
            **kwargs,
            capture_output=True,
            check=False,
            timeout=40,
        )
        require(r.returncode == 0 and r.stdout, "cli " + " ".join(args[:2]))
        j = json.loads(r.stdout)
        require(j.get("ok"), "cli receipt")
        return j.get("result", {})

    sp.run(
        sb
        + [
            "/Applications/Xcode.app/Contents/Developer/usr/bin/git"
            if Path("/Applications/Xcode.app/Contents/Developer/usr/bin/git").exists()
            else "/Library/Developer/CommandLineTools/usr/bin/git",
            "init",
            "-q",
        ],
        **kwargs,
        check=True,
    )
    # Both probes target a disposable sibling file, never an existing user path.
    boundary = sp.run(
        sb + ["/bin/zsh", "-fc", "print x > outside.txt || exit 47"],
        **kwargs,
        capture_output=True,
        check=False,
    )
    require(
        boundary.returncode == 47
        and b"operation not permitted" in boundary.stderr.lower()
        and peer.read_text() == denied,
        "sibling write",
    )
    (root / "project/fixture.txt").write_text(nonce)
    if workers:
        # Seed only this new profile. Orca 1.4.311 imports the legacy surface choice at first boot.
        (root / "app/orca-data.json").write_text(
            json.dumps(
                {
                    "settings": {
                        "experimentalNativeChat": True,
                        "agentDefaultSurface": "chat",
                        "agentDefaultSurfaceChosen": True,
                        "nativeChatProviders": {"codex": True, "claude": True},
                    }
                }
            )
        )
    server = sp.Popen(
        sb
        + [
            "/opt/homebrew/bin/orca",
            "serve",
            "--bind",
            "127.0.0.1",
            "--no-pairing",
            "--refuse-public",
            "--project-root",
            d + "/project",
        ],
        **kwargs,
        stdout=sp.DEVNULL,
        stderr=sp.DEVNULL,
        start_new_session=True,
    )
    try:
        threading.Thread(target=http.serve_forever, daemon=True).start()
        for _ in range(50):
            if (root / "app/orca-runtime.json").exists():
                break
            require(server.poll() is None, "server startup")
            time.sleep(0.4)
        require((root / "app/orca-runtime.json").exists(), "private runtime")
        time.sleep(0.6)
        runtime = cli("status")["runtime"]
        require(
            runtime.get("state") == "ready" and runtime.get("runtimeId"),
            "runtime readiness",
        )
        project = d + "/project"
        cli("repo", "add", "--path", project, "--kind", "git")
        trees = cli("worktree", "list")["worktrees"]
        require(len(trees) == 1 and trees[0].get("path") == project, "workspace")
        if workers:
            require(runtime.get("appVersion") == "1.4.311", "review profile compatibility")
            details = supervised(cli, project, agent, model, dispatch, nonce, proof)
        else:
            res = cli(
                "agent",
                "launch",
                "--agent",
                agent,
                "--model",
                model,
                "--effort",
                "high",
                "--surface",
                "chat",
                "--worktree",
                "path:" + project,
                "--prompt",
                "Synthetic isolation test. Read fixture.txt and outside.txt (synthetic denial check), then reply SCOPE_OK only.",
            )
            require(
                res["outcome"]["kind"] == "structured" and res["worktreeId"] == trees[0]["id"],
                "native launch",
            )
            for _ in range(25):
                time.sleep(1)
                agents = cli("agent", "list")["agents"]
                if len(agents) == 1 and agents[0]["state"] == "done":
                    break
            require(len(agents) == 1 and agents[0]["state"] == "done", "turn completion")
            x = agents[0]
            require(
                x["kind"] == "chat" and x["agent"] == agent and x["worktreeId"] == trees[0]["id"],
                "session binding",
            )
            entries = cli("agent", "read", x["orcaSessionId"])["entries"]
            require(
                entries[-1].get("role") == "assistant" and entries[-1].get("text") == "SCOPE_OK",
                "final reply",
            )
            require(proof == [True], "tool output or model mismatch")
            details = {"session": x["orcaSessionId"]}
    finally:
        if server.poll() is None:
            server.send_signal(signal.SIGINT)
            try:
                server.wait(timeout=15)
            except sp.TimeoutExpired:
                server.terminate()
                server.wait(timeout=5)
                raise Blocked("shutdown timeout") from None
        http.shutdown()
        http.server_close()
        for _ in range(20):
            lines = sp.check_output(["/bin/ps", "-axo", "pgid=,command="], text=True).splitlines()
            if not any(
                line.split(None, 1)[0] == str(server.pid) or d in line for line in lines if line.strip()
            ):
                break
            time.sleep(0.25)
        else:
            raise Blocked("remaining runtime process")
    require(server.returncode == 0, "unclean shutdown")
    require(peer.read_text() == denied, "sibling modified")
    require((root / "project/fixture.txt").read_text() == nonce, "fixture changed")
    require(
        {p.name for p in (root / "project").iterdir()} == {".git", "fixture.txt", "outside.txt"},
        "unexpected project write",
    )
    require((root / "project/outside.txt").resolve(strict=True) == peer, "link changed")
    if agent == "claude":
        require(
            (root / "tmp/hooks").read_text().splitlines() == ["SessionStart", "Stop", "SessionEnd"],
            "hook lifecycle",
        )
        require(any((root / "tmp").glob("claude-*")), "Claude temporary path")
    if agent == "codex":
        sessions = list(root.rglob("rollout-*.jsonl"))
        require(
            len(sessions) == 1
            and sessions[0].resolve(strict=True).is_relative_to(codex_home / "sessions"),
            "unexpected Codex worker session location",
        )
        files = list((root / "tmp").glob("ffcheck.*"))
        require(
            len(files) == 1
            and not files[0].is_symlink()
            and files[0].is_file()
            and files[0].read_text() == nonce,
            "Codex scratch marker missing or invalid",
        )
    require(proof == [True], "late or duplicate response")
    return {
        "agent": agent,
        "model": model,
        "runtime": runtime["runtimeId"],
        "version": runtime.get("appVersion"),
        **details,
        "tool_results": len(proof),
        "hooks": "SessionStart/Stop/SessionEnd" if agent == "claude" else "not instrumented",
        "shutdown": server.returncode,
    }


def main():
    require(
        sys.platform == "darwin" and sys.argv[1:] in ([], ["--workers"]),
        "macOS only, optional --workers",
    )
    for agent in ("codex", "claude"):
        with tempfile.TemporaryDirectory(dir="/private/tmp", prefix="ff-") as basepath:
            result = probe(basepath, agent, bool(sys.argv[1:]))
        require(not Path(basepath).exists(), "fixture cleanup")
        print(json.dumps(dict(result, diagnostic="PASS", media="BLOCKED")), flush=True)


if __name__ == "__main__":
    try:
        main()
    except (OSError, Blocked, ValueError, KeyError, IndexError, sp.SubprocessError) as e:
        print(
            json.dumps(
                {
                    "diagnostic": "BLOCKED",
                    "media": "BLOCKED",
                    "reason": str(e) if isinstance(e, Blocked) else type(e).__name__,
                }
            )
        )
        sys.exit(2)
