# Capabilities and limits

Film Flow describes a production method. Actual access depends on the current Orca environment, the selected models and the project's Workshop. A model name alone does not prove that a session can see video or hear sound.

## Before a new Run

| Need | When it is missing |
|---|---|
| Matching owner in SKILL.md and active global instructions | Stop. Report both values and let the user decide |
| [Verified Coordinator](#verify-sessions) with the listed model and effort | Offer the settled Brief for use in the correct session |
| `workshop/README.md` in the selected project | Stop. v7 has no built-in replacement |
| Permission for media, models and folders | Ask before opening or sending media |
| [Access boundary](#access-boundary) for roles requiring isolation and requests confined to named folders | Stop before media access, explain the exposure and let the user decide |
| Support for every required deliverable and every effect the Brief marks as required | Explain the missing support before starting. Do not drop or replace it for the user |
| Versions required by a [protected project](#protected-projects) | Stop. Report the required and installed versions. Do not downgrade or leave out the contract |
| [Protected boundary](#protected-boundary) for every role in Protected mode, with its [evidence](#evidence-for-the-boundary) confirmed | Stop before any media access. Name the role and what it could open. Permission does not replace the boundary |
| [Personal](#personal) only with explicit user choice, risk acceptance and scope | Stay at the Brief. Never infer consent from missing isolation |

The Workshop guide must explain how to list sources and make proxies, view a range, render a range, assemble a full preview and output an approved revision. When the Director is open, it must also explain how to make neutral Pilot copies. Its owner decides the tools and commands. Do not create temporary substitutes during a film Run.

## Verify sessions

1. Before creating or resuming a Run, identify the active Orca chat and selected project. Compare actual model and named effort with [the table](../SKILL.md#roles-and-models). A conflict blocks work. Keep the Orca session ID as owner, distinct from Codex thread and turn IDs.
2. **Only if Orca omits model or effort**, use Film Me's read-only `.venv/bin/python -m workshop session` from its project root, with no arguments or Run. It must identify the current process's `ORCA_AGENT_SESSION_ID` and `CODEX_THREAD_ID`, one matching Orca-origin log, this project and its active turn. Compare `orca_session`, `thread`, `turn`, `source` (`codex_rollout`), `model` and `effort` against the current session and all available Orca values. Require `gpt-6.3-astra` and `xhigh`. Reject missing or ambiguous evidence, earlier or finished turns, subagents, mismatches and conflicting actual use. Report the sanitized cause and stop. Never browse logs by date or title, copy messages or paths, or grant home access to a Protected session. If the authorized host cannot return just this evidence for that session, stop.
3. For a worker, link its real Dispatch and session in Orca. Use actual values from `worker-show --dispatch DID --full --json` under the installed orchestration guide or that session's host display. When Orca leaves values blank, the user may confirm the applied model and named effort on that chat's screen together with its session ID. This option is for workers only. Recheck on continuation or session change. Stop the role on any conflict, missing link or unresolved value.

Requested flags, defaults, model lists, self-reports and inferred numeric effort prove nothing. Never apply Coordinator evidence to a worker.

## Permission

Running Orca locally can still send model inputs outside the device. Treat sources, proxies, audio, transcripts, notes, previews and graphic sources as separate inputs. Before sharing one, confirm that the Brief covers that material and that model.

- Reading a folder does not grant permission to send its media to a model.
- Permission for a masked preview does not cover the unmasked source or an editing project that contains it.
- Permission for one model does not cover an extra Scout, close look or Audience.
- Paid calls, publishing and external delivery need separate decisions.

If a permission prompt is denied, stop that work. Do not reach the same result through another tool, model or folder. Tell the user what remains blocked and what choice is available.

## Media access

Video and sound access through the current Orca setup is still unconfirmed. Do not create a trial Task to find out. Each viewer reports the ranges it actually watched and heard during the real work. Reading text, viewing stills, watching motion and hearing sound are separate abilities, so report them separately.

If a required picture or sound cannot be accessed, stop that Task and the work that depends on it. A still image, transcript or another model's description does not count as watching or listening. When a source has no original audio, record that fact.

## Blind roles

These packet rules cover both modes. In Personal, use separate sessions and folders with anonymous cuts. Never claim enforced blindness or independent viewing.

A compared Pilot candidate receives only a neutral Brief, one shared event, the common directing guide, necessary Workshop instructions and its own output folder. Both candidates get the same unchanged [directing guide](directing.md). The Audience receives only the chosen preview and a short description of the intended viewer.

Place permitted copies in the role's packet folder. Use neutral file and Task names. Leave out these items.

- Run history, private notes and paths to sibling work
- Other candidates, model names and the Director's identity
- Story, edit decisions and Pilots when preparing the Audience packet
- User comments and earlier impressions
- Personal taste notes, reference cards and project Skills
- Release records, held ranges and the reasons for them
- Graphics catalogs, templates, drawing sources, requests and job IDs from other sessions, the Brief's list of effects, the graphics parts of the Workshop guide and of this Skill, and any remark that such material exists or was withheld

Both compared candidates get the same small set of editing actions. [Project graphics](#project-graphics), custom code and skin finishing stay closed to both until approval 1.

Use a new session for each blind role. The Audience session must not have worked on a Pilot. Avoid providing links that lead back to a folder with excluded material.

## Access boundary

Projects without a contract need a boundary for every blind role and every request confined to named folders. Protected mode extends this to every role. [Personal](#personal) uses scoped packets in a shared workspace instead and cannot satisfy a requirement for enforced restrictions. Settle permission and put any required boundary in place before the worker can open media.

A worker started with `--worktree current` may be able to open more than its packet. Neither that option nor written instructions isolate it. Where isolation is required, use an access boundary or packet-only workspace supported by the installed Orca guide. If the current environment cannot hold a required boundary, stop before media access and explain the exposure. Do not call the result blind or independent when that separation was not maintained.

After approval 1, a chosen candidate needs more than its blind packet. Once its [session is confirmed](handoff.md#continue-the-same-director), use the guide to open only the inputs, `moments.md` and revision folder that the Brief permits for the full work. In a protected project, those inputs are copies released to that session under the chosen mode. If the same session cannot receive that access, stop and ask the user.

## Protected projects

This section applies only when the project's `workshop/README.md` declares a protected Workshop contract. Every other project keeps the ordinary rules and records no contract. Both Film Me modes use these release and withdrawal rules. This Skill pairs with Film Me v1.3.0, contract `1.3` and engine `5`. Its commands, its boundary declaration and its rules for people, framing, places, captions, graphics and finish stay in its own guide.

Before creating the Run, compare the Skill version, workflow, contract and engine named in the guide with the loaded Skill and the installed Workshop. All four must match, and the shared name v7 does not prove that they do. Contracts 1.0–1.2 keep their original Skill, Workshop, engine, isolation rules and records.

In the Brief, also settle who may appear unmasked, whose voice may be used and what each role and model may receive. Record the versions as shown in the [Run record](handoff.md#run-record).

### Personal

Only for the user's own footage on a trusted device. Before Run creation explain that the shared account can expose originals, private records and other roles' work. Neither file boundaries nor network destinations are enforced. Workshop cannot prevent direct access or forged records. Recall of material already sent is uncertain. If the user requires isolation, use Protected or stop at the Brief. Require explicit choice and acceptance of these risks, local input scope, roles, models and purposes. Never create `private/boundary.json` for Personal.

Keep the same permitted files and actions as in the table below. Only the local Workshop processes originals. The Coordinator may invoke approved local CLI actions by ID and receive IDs, states and sanitized errors. Use [Personal handoff](handoff.md#personal-handoff) for permission and delivery. Keep the approved model connection as the only permitted network use. New graphic code still requires an offline render VM. Nobody may answer a user's confirmation for them.

### Protected boundary

Every model session in **Protected mode** works behind an enforced technical boundary, whether or not its role is blind. This covers the Coordinator, Scout, Close look, named or chosen Director, each Pilot candidate, the Audience and Technical recovery. Put it in place before the Run is created, because Ingest already handles originals.

| Who | Can open |
|---|---|
| Model session | Its own request and packet, the copies, notes and edits released to it, its output folder and the Run records it writes |
| Local Workshop and the user only | Originals, `input/`, `cache/`, all of `private/` including unreleased previews, ranges, neutral copies and `frozen/` analysis, original names and paths, and any file not released to that session |
| Isolated renderer, when the project offers graphics | The source of one request, the approved local runtime, fonts and kit, and one empty temporary output |

- Permitted inputs are read-only. A session writes only to its assigned output and records. No session loads personal instructions, Skills or tools that the user has not allowed for that role.
- The approved model connection is the only outbound exception, and it reaches only its approved destination. A session's tools, the renderer and the Workshop have no outbound access at all, not even to that destination. They cannot use a host control socket or borrow a shared service that can send data out. No remote service renders, stores or previews any part of the film.
- Code written by a Director runs only in the isolated renderer. If that isolation is missing, new graphics are unavailable. Do not run the code in the Workshop or in a model session instead.
- A model session asks for a Workshop action by Run, source, revision, attempt or release ID. The action runs outside that session's access and returns IDs, versions, states and sanitized errors. It never returns an original name, an original path or a private record.
- An action that works only because the session itself can reach the originals does not meet this condition. Neither does an instruction not to look.
- Only the user and the local Workshop inspect originals. When a copy leaves a question open, the user looks in the Workshop's local review and returns the decision without the private detail.
- The boundary holds through Pilot, Review, every follow-up and handoff, Resume and Master. Confirm it again before releasing a packet to a new or continued session. A wider scope adds released copies and nothing else.
- If the environment cannot enforce this for a role, block that role before any media access. Do not create a Run whose route needs it. Name the role and what it could reach. The user's permission does not replace the boundary.

### Evidence for the boundary

In Protected mode, work starts only when every condition below is explicitly allowed and confirmed for the whole route. A refusal, an open question and a condition nobody can confirm all block it.

| Condition | What people confirm |
|---|---|
| Permission | The user has allowed the source range, each role and model on the route, and the purpose and limits for picture, sound and copies. Each actual session is confirmed and added before it is assigned a packet |
| Files | The user and the operator have read the actual isolation settings of every role, including the Coordinator and Scout. No path leads to another role's work, the host home folder, originals, analysis or personal Skills |
| Network | The actual VM or host policy lets only the approved model connection out, and only to its approved destination. The same policy blocks all outbound traffic from session tools, the renderer and the Workshop, with no exception for the model destination |
| Continuity | Orca can start the requested model and effort inside that boundary and return to the same Director session there |
| Tools | Every required engine is already on the device and its license allows this use |

- People gather this by reading the real settings. Do not simulate it, start a trial Task, attempt a forbidden access or write a script to produce it.
- An instruction, a worker option, the user's consent, a packet record and an empty transfer log are not evidence.
- The project's guide names where the user records the identifier of each setting or decision and the time it was confirmed. The record can be written once the Run folder exists, but before the first Workshop action. It holds no paths, accounts or personal details. No model session reads or writes it, and the Coordinator learns only whether the route is cleared.
- Confirm again when a role or session changes and just before each follow-up. If a condition stops holding, stop that role and withdraw the copies it received.
- No option that confines a worker to its packet has been confirmed in the installed Orca guide. Whether the current Orca setup can run a protected film is therefore unconfirmed. Do not replace Orca with sessions started by hand. Planning and approved development can continue while this stays open.

### Releases

A release lets one recipient use one exact protected copy. The Workshop makes the copy on the device, records the release and places the copy in that recipient's packet folder. The Coordinator requests this by ID and must never open a copy released to another role.

| Part | What the release fixes |
|---|---|
| Source | Run, source ID, version, file hash, kind of media, exact picture and sound ranges |
| Recipient | Role, actual model, session, purpose, and the faces and voices allowed |
| Delivered file | Protection and orientation versions, release ID, file hash and delivery time |

- Any change to a part needs another release. Approval 1 does not extend a candidate's release to the rest of the footage.
- If Orca reports a different model or a fresh session, the release does not carry over. Revoke it and stop that role.
- Releases cover proxies, range views, stills, sound, transcripts, notes, Pilots, neutral copies, previews, Masters and packet copies. A derived file gets its own record and never exceeds the permission of its inputs.
- Catalog details, kits and graphic sources are production material. They need their own permission and open no source footage.
- A render with a newly drawn graphic goes to another model session only after the user has looked at it locally. The Workshop cannot recognize a name, quote or likeness that was drawn as pixels. If one appears without permission, hold that render and everything made from it.
- Each delivery or reuse of a Master needs current permission for that exact file, recipient and purpose, recorded by the Workshop. Approvals 2 and 3 and permission for its preview do not supply it. The user may watch the file locally without one.
- Permission to show a face does not cover a voice, a document or another person in the same shot.
- Read the current state just before delivery and before reusing a copy or cached file. A cache entry is never permission.
- Hold a range while its protection is uncertain. Hold the delivery while permission, required isolation or revocation state is unknown.

These are conditions on input and permission. They do not judge the film.

### Revocation and exposure

A revocation takes effect at once and overrides earlier releases, approvals and cache entries. The Workshop records it, and the Coordinator holds the file, its copies and everything made from it.

If protected material reached a recipient, follow this order.

1. Stop delivery, approval and publication of the affected files. Revoke the release and quarantine the copies and derived files.
2. Have the Workshop record the file hash, range, role, model, delivery time and what has been confirmed so far.
3. Tell the user at once without repeating the sensitive detail. Say that recall of material already sent cannot be guaranteed. Delete files or contact an outside service only on the user's instruction.
4. Return to the earliest affected stage. Any extra model call stays within the current permission and budget.

| What was affected | Continue from |
|---|---|
| Discover | New protected copies and release scope, then updated notes |
| Pilot | A new Pilot under the same protected conditions, then approval 1 |
| A graphic or the material it uses | A new Pilot or revision with the graphic made again, then the approval for that stage. An optional graphic may be left out instead. The user decides about a required one |
| Edit or any later stage | A new revision, then approval 2 |
| Direction of the film | Approval 1 |

## Project graphics

This section applies only when a protected project's Workshop guide offers graphics, caption styles or scene effects. Every other project needs none of it and keeps the titles and overlays its own guide describes. The guide lists engines, materials, effects and limits. Film Flow needs to know only which actions are offered and who may use them.

Only a named Director, or the chosen Director after approval 1, can receive these actions. The parts build on each other in this order. A matching contract version does not mean that every part is ready. Treat a part as unavailable until the guide says it is supported, and do not list it in a packet.

| Part | What the Director can do | What must be in place first |
|---|---|---|
| Graphics and caption styles | Draw a silent transparent graphic for one cut, or give one caption its own style | Matching contract, confirmed mode requirements and an offline render VM for anything drawn as code |
| Scene effects | Ask the Workshop to combine permitted shots, people and graphics in one frame | The first part, with frozen previews and withdrawal that cover every layer |
| Reuse | Start from a template saved from an earlier film | The first part, and the user's separate approval of that template |

- **Choose.** Start from what the scene needs. The catalog shows only entries permitted for that session, and details follow for the entries the Director picks. Never reveal the names or number of entries that session cannot use. An empty result is normal. Adopting, changing, drawing something new and leaving out an optional effect are equal choices, and the Coordinator does not make them. An effect the Brief requires is dropped or replaced only when the user decides so.
- **Make.** The Director writes source in its own edit folder and sends a [Workshop request](handoff.md#workshop-requests). The renderer works offline and receives no footage, transcript, tracking data or position of a person. It installs and downloads nothing, opens no URL and returns one silent result. When it runs in a separate VM, only the user carries the request bundle in and the result out.
- **Words.** Dialogue and confirmed public place names stay with the Workshop's own captions and titles, which keep their text, timing and protection. A drawing never replaces them.
- **Layers.** Every shot in an effect needs edit permission, including one hidden behind another layer. Protection stays in force through the whole effect. An effect never uncovers a person, widens a permitted range, moves dialogue or adds sound.

| When something is missing | Response |
|---|---|
| An optional effect, or an engine or license that only optional effects need | Mark it unavailable and return the choice to the Director |
| An effect the Brief requires, for any reason, including a missing engine or license | Hold that range, give the reason and wait for the user's decision. Do not replace or drop it |
| Settled protection for the new framing, or steady tracking of the subject | Hold that range. For an optional effect, the Director may choose a still placement, another shot or no effect. For a required effect, those are choices for the user, so report the failure and wait |

### Directing with graphics

Copy the list below into the packet of a Director who may use project graphics. The shared [directing guide](directing.md) does not cover this subject, so both compared candidates can receive that guide unchanged.

- Look at the footage first. An optional graphic or effect earns its place only when the cut, the pause and the sound cannot do the same job. Many scenes need none.
- Use only the actions and materials named in your packet.
- Choosing a technique, changing one, drawing something new and leaving out an optional one are equal choices.
- Start from a line, a gesture, a reaction or a cut, so the movement answers something in the scene.
- Watch it with the talk before and after. If it hides a face, an action or a word, move or change it and watch the join again. An optional one can also come out.
- Put spoken words in captions and permitted place names in titles. Do not draw dialogue, a private name or a quote into a picture.
- Give a single caption its own look only when the moment asks for it.
- When two angles share the frame, follow one conversation. Suggest that they are simultaneous only when a shared sound or action shows it.
- An effect never uncovers a protected person, changes what happened or adds sound.
- Use a template, font or image only when its license allows this use. If that is unclear, do not use it, and ask.
- Never drop or replace an effect the Brief requires. If it cannot be made, loses track of its subject or harms the scene, stop work on that range, report the range and the reason, and wait for the user's decision.

### Reuse and withdrawal of graphics

What a Director makes stays in that film by default. Saving it for another film is a separate user decision that names the source, the allowed use and the version. Approval 3 does not include it. The Coordinator then asks the Workshop to save it.

- A saved template holds adjustable source with its rights and dependencies. It holds no original, protected copy, transcript, dialogue, real place name, tracking data or preview. If its independence from the film's sources is uncertain, do not save it.
- Another film needs new permission and a new render of the template. A blind role never learns that it exists.
- A retired item cannot be chosen for new work. A revoked item also blocks every revision that used it, any reuse and the Master.
- A graphic depends on the material it uses and on everything its Director had received from the film when it was made. Withdrawing any of these can mean making the graphic again, even when the withdrawn range looks unrelated.

## Protected material

Pause input and delivery when a protected face, voice, location, document or name remains without permission. If exposure is found after sharing, stop further sharing, tell the user which file and range are affected and avoid repeating the sensitive detail. Continue with a safe revision after the user decides.

Keep personal taste, source media, conversations, faces and locations inside the video project. Do not copy them into this Skill or its repository.

## Limits

| Item | Starting limit |
|---|---|
| Close look | Only ranges the Scout held back, up to 10% of total source duration covered by Discover. Count overlap once |
| Pilot | One per candidate |
| Audience review | One |
| Retry after a confirmed tool error | One per Task. Workshop work without a Task, and each [Workshop request](handoff.md#workshop-requests) inside one, gets one per operation, however many attempt folders or request IDs exist |
| Total tokens and paid amount | Set by the user. Paid amount starts at 0 |

When a count or range limit is reached, stop only that additional work. If the user set a total token or paid limit, hold a new call when it may cross the limit or when required usage cannot be measured. If the user set no token limit, use the count limits. The user may approve a specific extra amount.

## Permission, partial work and failure

| State | Response |
|---|---|
| Permission missing or denied | Hold the affected work and ask for a decision |
| Partial result | Keep it, name the missing range and hold dependent work |
| Confirmed failure | Keep the output and the sanitized error. Retry once after the writer is released and the cause is fixed. Any further retry needs the user's explicit approval |
| No signal or unclear state | Treat it as unknown. Use the installed recovery guide and avoid duplicate work |
| Codec or render blockage | Technical recovery may read the sanitized error and suggest a fix. It does not receive media, edit the film or write code |

Describe a failure precisely with its step, tool, source ID, range and error code or message. Remove secrets, account details and personal information before that text enters a report, packet, record or log. If an error exposes a secret, state only its kind and where it appeared.

If the Director misses part of a film, the preview is still partial. If the Audience misses a range, its impressions apply only to what it saw and heard. Let the user decide whether an optional gap is acceptable. A gap in a required item keeps the work open.

## Delivery

The default deliverable is a video at the requested resolution. Include CapCut projects, SRT files or portable packages only when both the Brief and the Workshop support them. An editing project may contain unmasked media, hidden clips and local paths, so its delivery needs separate permission. In a protected project, a Master also needs current permission for that exact file, as described in [Releases](#releases).

State which final file was watched and heard, on which device when known, and what remains unconfirmed. Do not close the film as complete while a required viewing or deliverable is missing. In a protected project, the user's [full viewing of the Master](stages.md#9-master) is always required.
