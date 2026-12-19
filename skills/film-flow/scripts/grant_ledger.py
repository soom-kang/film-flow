"""Single-host trial authorizations. Only the owner may register trusted grants."""

import json
import os
import socket
import sqlite3
from contextlib import closing, contextmanager
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from uuid import uuid4

from v6_policy import require, validate_grant

SCOPE = ("mode", "version", "policy_sha256", "budget_ref", "target")


def encoded(obj):
    return json.dumps(obj, sort_keys=True, allow_nan=False, separators=(",", ":"))


@contextmanager
def transaction(path, create=False):
    path = Path(path)
    require(path.parent.stat().st_uid == os.getuid() and not path.parent.stat().st_mode & 0o077)
    if create and not path.exists():
        os.close(os.open(path, os.O_CREAT | os.O_EXCL, 0o600))
    require(
        not path.is_symlink()
        and path.is_file()
        and path.stat().st_uid == os.getuid()
        and not path.stat().st_mode & 0o077
        and path.stat().st_nlink == 1
    )
    with closing(sqlite3.connect(path.absolute().as_uri() + "?mode=rw", uri=True)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        if create:
            db.execute("""CREATE TABLE IF NOT EXISTS grants
                (id TEXT PRIMARY KEY, body TEXT NOT NULL, digest TEXT NOT NULL,
                 host TEXT NOT NULL, revoked INTEGER DEFAULT 0)""")
            db.execute("""CREATE TABLE IF NOT EXISTS uses
                (ref TEXT PRIMARY KEY, id TEXT, request TEXT UNIQUE, payload TEXT,
                 run TEXT UNIQUE, released INTEGER DEFAULT 0)""")
            db.execute("CREATE UNIQUE INDEX IF NOT EXISTS active ON uses(id) WHERE released=0")
        yield db


def register(path, grant):
    validate_grant(grant, datetime.now(timezone.utc).isoformat())
    with transaction(path, True) as db:
        body = encoded(grant)
        db.execute(
            "INSERT INTO grants(id,body,digest,host) VALUES (?,?,?,?)",
            (grant["ref"], body, sha256(body.encode()).hexdigest(), socket.gethostname()),
        )


def revoke(path, grant_id):
    with transaction(path) as db:
        require(db.execute("UPDATE grants SET revoked=1 WHERE id=?", (grant_id,)).rowcount == 1)


def authorized(db, key):
    row = db.execute(
        "SELECT body,digest FROM grants WHERE id=? AND host=? AND revoked=0", (key, socket.gethostname())
    ).fetchone()
    require(row is not None and isinstance(row[0], str) and sha256(row[0].encode()).hexdigest() == row[1])
    grant = json.loads(row[0])
    validate_grant(grant, datetime.now(timezone.utc).isoformat())
    require(grant["ref"] == key)
    return grant


def reserve(path, grant, request_id, payload):
    require(isinstance(request_id, str) and request_id.strip() and isinstance(payload, dict))
    digest = sha256(encoded(payload).encode()).hexdigest()
    key = grant["ref"]
    with transaction(path) as db:
        require(encoded(authorized(db, key)) == encoded(grant))
        require(all(encoded(payload[k]) == encoded(grant[k]) for k in SCOPE if k in payload))
        old = db.execute(
            "SELECT ref,id,request,payload,released FROM uses WHERE request=? OR (id=? AND released=0)",
            (request_id, key),
        ).fetchall()
        if old:
            require(len(old) == 1 and old[0][1:] == (key, request_id, digest, 0))
            return old[0][0]
        ref = uuid4().hex
        db.execute(
            "INSERT INTO uses(ref,id,request,payload) VALUES (?,?,?,?)", (ref, key, request_id, digest)
        )
        return ref


def settle(path, ref, run_id):
    require(isinstance(run_id, str) and run_id.strip())
    with transaction(path) as db:
        row = db.execute("SELECT id,run FROM uses WHERE ref=? AND released=0", (ref,)).fetchone()
        require(row and row[1] in (None, run_id))
        authorized(db, row[0])
        db.execute("UPDATE uses SET run=? WHERE ref=?", (run_id, ref))


def release(path, ref, result):
    require(result == "NOT_CREATED")
    with transaction(path) as db:
        require(
            db.execute(
                "UPDATE uses SET released=1 WHERE ref=? AND run IS NULL "
                "AND id IN (SELECT id FROM grants WHERE host=?)",
                (ref, socket.gethostname()),
            ).rowcount
            == 1
        )


def check(path, ref, run_id, run=None):
    try:
        with transaction(path) as db:
            row = db.execute(
                "SELECT id FROM uses WHERE ref=? AND run=? AND released=0", (ref, run_id)
            ).fetchone()
            require(row)
            grant = authorized(db, row[0])
            if run is None:
                return True
            require(
                isinstance(run, dict)
                and run.get("run_id", run_id) == run_id
                and run.get("grant_reservation_ref", ref) == ref
                and type(run["version"]) is int
            )
            return all(grant[k] == run[k] for k in SCOPE)
    except (ValueError, OSError, sqlite3.Error, KeyError, TypeError):
        return False
