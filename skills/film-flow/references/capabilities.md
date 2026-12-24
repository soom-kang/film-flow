# Capabilities and limits

Film Flow describes a production method. Actual access depends on the current Orca environment, the selected models and the project's Workshop. A model name alone does not prove that a session can see video or hear sound.

## Before a new Run

| Need | When it is missing |
|---|---|
| Matching owner in SKILL.md and active global instructions | Stop. Report both values and let the user decide |
| Coordinator session that uses the listed model and effort | Offer the settled Brief for use in the correct session |
| `workshop/README.md` in the selected project | Stop. v7 has no built-in replacement |
| Permission for media, models and folders | Ask before opening or sending media |
| [Access boundary](#access-boundary) for blind roles and requests confined to named folders | Stop before media access, explain the exposure and let the user decide |
| Support for every required deliverable | Explain the missing support before starting |
| Versions required by a [protected project](#protected-projects) | Stop. Report the required and installed versions. Do not downgrade or leave out the contract |
| [Protected boundary](#protected-boundary) for every role in a protected project | Stop before any media access. Name the role and what it could open. Permission does not replace the boundary |

The Workshop guide must explain how to list sources and make proxies, view a range, render a range, assemble a full preview and output an approved revision. When the Director is open, it must also explain how to make neutral Pilot copies. Its owner decides the tools and commands. Do not create temporary substitutes during a film Run.

## Permission

Running Orca locally can still send model inputs outside the device. Treat sources, proxies, audio, transcripts, notes and previews as separate inputs. Before sharing one, confirm that the Brief covers that material and that model.

- Reading a folder does not grant permission to send its media to a model.
- Permission for a masked preview does not cover the unmasked source or an editing project that contains it.
- Permission for one model does not cover an extra Scout, close look or Audience.
- Paid calls, publishing and external delivery need separate decisions.

If a permission prompt is denied, stop that work. Do not reach the same result through another tool, model or folder. Tell the user what remains blocked and what choice is available.

## Media access

Video and sound access through the current Orca setup is still unconfirmed. Do not create a trial Task to find out. Each viewer reports the ranges it actually watched and heard during the real work. Reading text, viewing stills, watching motion and hearing sound are separate abilities, so report them separately.

If a required picture or sound cannot be accessed, stop that Task and the work that depends on it. A still image, transcript or another model's description does not count as watching or listening. When a source has no original audio, record that fact.

## Blind roles

A compared Pilot candidate receives only a neutral Brief, one shared event, the common directing guide, necessary Workshop instructions and its own output folder. The Audience receives only the chosen preview and a short description of the intended viewer.

Place permitted copies in the role's packet folder. Use neutral file and Task names. Leave out these items.

- Run history, private notes and paths to sibling work
- Other candidates, model names and the Director's identity
- Story, edit decisions and Pilots when preparing the Audience packet
- User comments and earlier impressions
- Personal taste notes, reference cards and project Skills
- Release records, held ranges and the reasons for them

Use a new session for each blind role. The Audience session must not have worked on a Pilot. Avoid providing links that lead back to a folder with excluded material.

## Access boundary

Every blind role needs a boundary. So does any request that the user confined to named folders. A protected project extends this to every role, as described in [Protected boundary](#protected-boundary). Settle permission and put the boundary in place before the worker can open media.

A worker started with `--worktree current` may be able to open more than its packet. Neither that option nor written instructions isolate it. Use an access boundary or packet-only workspace supported by the installed Orca guide. If the current environment cannot hold the boundary, stop before media access and explain the exposure. Do not call the result blind or independent when that separation was not maintained.

After approval 1, a chosen candidate needs more than its blind packet. Once its [session is confirmed](handoff.md#continue-the-same-director), use the guide to open only the inputs, `moments.md` and revision folder that the Brief permits for the full work. In a protected project, those inputs are copies released to that session, inside the same boundary. If the same session cannot receive that access, stop and ask the user.

## Protected projects

This section applies only when the project's `workshop/README.md` declares a protected Workshop contract. Every other project keeps the ordinary rules and records no contract. Film Me is one protected project, with contract `1.1` and engine `4`. Its commands and its rules for people, framing, places, captions and finish stay in its own guide.

Before creating the Run, compare the Skill version, workflow, contract and engine named in the guide with the loaded Skill and the installed Workshop. The shared name v7 does not prove that they match. In the Brief, also settle who may appear unmasked, whose voice may be used and what each role and model may receive. Record the versions as shown in the [Run record](handoff.md#run-record).

### Protected boundary

Every model session in a protected project works behind an enforced technical boundary, whether or not its role is blind. This covers the Coordinator, Scout, Close look, named or chosen Director, each Pilot candidate, the Audience and Technical recovery. Put it in place before the Run is created, because Ingest already handles originals.

| Who | Can open |
|---|---|
| Model session | Its own request and packet, the copies, notes and edits released to it, its output folder and the Run records it writes |
| Local Workshop and the user only | Originals, `input/`, `cache/`, all of `private/` including unreleased previews, ranges, neutral copies and `frozen/` analysis, original names and paths, and any file not released to that session |

- A model session asks for a Workshop action by Run, source, revision, attempt or release ID. The action runs outside that session's access and returns IDs, versions, states and sanitized errors. It never returns an original name, an original path or a private record.
- An action that works only because the session itself can reach the originals does not meet this condition. Neither does an instruction not to look.
- Only the user and the local Workshop inspect originals. When a copy leaves a question open, the user looks in the Workshop's local review and returns the decision without the private detail.
- The boundary holds through Pilot, Review, every follow-up and handoff, Resume and Master. Confirm it again before releasing a packet to a new or continued session. A wider scope adds released copies and nothing else.
- If the environment cannot enforce this for a role, block that role before any media access. Do not create a Run whose route needs it. Name the role and what it could reach. The user's permission does not replace the boundary.

### Releases

A release lets one recipient use one exact protected copy. The Workshop makes the copy on the device, records the release and places the copy in that recipient's packet folder. The Coordinator requests this by ID and cannot open a copy released to another role.

| Part | What the release fixes |
|---|---|
| Source | Run, source ID, version, file hash, kind of media, exact picture and sound ranges |
| Recipient | Role, actual model, session, purpose, and the faces and voices allowed |
| Delivered file | Protection and orientation versions, release ID, file hash and delivery time |

- Any change to a part needs another release. Approval 1 does not extend a candidate's release to the rest of the footage.
- If Orca reports a different model or a fresh session, the release does not carry over. Revoke it and stop that role.
- Releases cover proxies, range views, stills, sound, transcripts, notes, Pilots, neutral copies, previews, Masters and packet copies. A derived file gets its own record and never exceeds the permission of its inputs.
- Each delivery or reuse of a Master needs current permission for that exact file, recipient and purpose, recorded by the Workshop. Approvals 2 and 3 and permission for its preview do not supply it. The user may watch the file locally without one.
- Permission to show a face does not cover a voice, a document or another person in the same shot.
- Read the current state just before delivery and before reusing a copy or cached file. A cache entry is never permission.
- Hold a range while its protection is uncertain. Hold the delivery while permission, isolation or revocation state is unknown.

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
| Edit or any later stage | A new revision, then approval 2 |
| Direction of the film | Approval 1 |

## Protected material

Pause input and delivery when a protected face, voice, location, document or name remains without permission. If exposure is found after sharing, stop further sharing, tell the user which file and range are affected and avoid repeating the sensitive detail. Continue with a safe revision after the user decides.

Keep personal taste, source media, conversations, faces and locations inside the video project. Do not copy them into this Skill or its repository.

## Limits

| Item | Starting limit |
|---|---|
| Close look | Only ranges the Scout held back, up to 10% of total source duration covered by Discover. Count overlap once |
| Pilot | One per candidate |
| Audience review | One |
| Retry after a confirmed tool error | One per Task. Workshop work without a Task gets one per operation, however many attempt folders exist |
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
