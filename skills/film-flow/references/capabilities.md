# Capabilities and limits

Film Flow describes a production method. Actual access depends on the current Orca environment, the selected models and the project's Workshop. A model name alone does not prove that a session can see video or hear sound.

The sections up to [Delivery](#delivery) describe a new film under contract 1.4. [Protected projects](#protected-projects) is for resuming a Run that already records contract 1.0 to 1.3.

## Before a new Run

| Need | When it is missing |
|---|---|
| Matching owner in SKILL.md and active global instructions | Stop. Report both values and let the user decide |
| [Coordinator](#verify-sessions) with the listed model and effort | Keep the Brief and name the session that can start the film |
| `workshop/README.md` in the selected project | Stop. v7 has no built-in replacement |
| Film Me v1.4.1 with workflow v7, contract `1.4` and engine `6` | Stop and name the version needed. Do not fall back to an older contract or mode |
| Footage the user named | Ask which footage is meant |
| Support for every deliverable and effect the user requires | Explain the missing support before starting. Do not drop or replace it for the user |

The Workshop guide must explain how to open sources, view a range, render a range, assemble a full preview, make neutral Pilot copies and output an approved revision. Another video project may supply its own Workshop. Use the commands in its guide and the same three decisions. Do not create temporary substitutes during a film Run.

## Verify sessions

1. Before creating or resuming a Run, identify the current session from Orca's own record and compare its model and named effort with [the table](../SKILL.md#roles-and-models). Keep the Orca session ID as owner, distinct from Codex thread and turn IDs.
2. For a new film, if the Coordinator's values cannot be read automatically or do not match, keep the Brief and explain which session is needed. Do not ask the user for a session number, a screenshot of settings or a terminal command.
3. For a worker, read the actual values Orca reports for its Dispatch, such as `worker-show --dispatch DID --full --json` under the installed guide. If they differ from the request, stop that role, because a change of model is the user's decision. If Orca leaves them blank, record `unknown` and continue with the requested settings.

Requested flags, defaults and a model's own claim are not reported values. Never record them as such.

**Resume only, contracts 1.0 to 1.3.** Every role needs confirmed actual settings before it receives a copy. Under 1.3, only if Orca omits the Coordinator's model or effort, use Film Me's read-only `.venv/bin/python -m workshop session` from its project root, with no arguments. Its `orca_session`, `thread`, `turn`, `source` (`codex_rollout`), `model` and `effort` must match the current session, this project and its active turn. Reject missing, ambiguous or conflicting evidence and stop. Never browse logs by date or title, and never grant home access to a Protected session. For a worker whose values Orca leaves blank, the user may confirm the model and effort on that chat's screen together with its session ID. Stop the role while any value stays unresolved.

## Permission

A request to make a film covers the default crew and the scenes and sound their work needs. Tell the user once that this material may reach the model providers, then go on without waiting. Running Orca locally does not keep model inputs on the device.

- Apply limits before observing or assigning. Preserve separate picture and sound ranges. A sound exclusion covers levels, transcripts and audio copies too. If a limit makes a step impossible, explain only that limit.
- Use only the material the assignment needs through the authorized model connection. No separate uploads, paid API calls, installations or alternate sessions.
- Extra charges, publishing, delivery outside the production and a change of model need the user's explicit request.
- If a permission prompt is denied, stop that work. Do not reach the same result through another tool, model or folder. Tell the user what remains blocked and what choice is available.

## Media access

**Contract 1.4 only.** Use the tools available in the assigned session during the actual work. Orca's request carries instructions. A path in it, a local player, a generated file or a tool description gives no evidence of what reached a model. Never run a trial call to find out. In Film Me use [these requests](handoff.md#observation-requests).

| Session | What to use |
|---|---|
| Antigravity · Helium or Neon | Use the timed samples and sound actually returned. Never assume fine seeking, a particular frame rate or an audio track. |
| Codex · Astra | Open images in time order with an image tool such as `view_image`. Read timing and transcript text. Audio support in a model catalog or API says nothing about this Orca session's tools. |
| Claude Code · Opus | Use `Read` for individual images, plus text for timing, levels and transcripts. Use short intervals for small expressions that resizing can hide. No direct listening. |

**Sound.** Request only the permitted interval. `--sound` provides level information. Add `--transcribe` for local speech timing. Keep “not requested”, “no audio”, extraction failure and transcription failure distinct. An empty transcript cannot establish silence. For a WAV, the Coordinator must first confirm a permitted tool that returns audio to this exact session and record it in the assignment. Only that tool returning the sound itself counts as hearing it. No WAV for initial owner observation, Pilots or Opus. Never substitute a whole-source transcript or another copy.

**Judgment.** Samples, words and levels can support ordinary timing decisions. A single frame cannot establish movement. Without direct sound, leave tone, voice quality, noise, overlapping speech and the actual mix open. Report what the tools returned, time gaps and any sound for the user to judge in the Pilot or full preview. If a required scene, effect or requested sound judgment lacks evidence, seek another permitted range that satisfies it. If none works, report the interval and reason, hold that decision and keep working elsewhere. No dependent edit goes forward as complete or adopted until the requirement is resolved. Keep the three approvals.

## Role unavailable

| Role | Response |
|---|---|
| Scout, Close look or Audience | Skip it and continue |
| One of two Director candidates | Finish the local preparation, then ask whether to go on with the available Director alone. If the user already named that Director, continue without asking |
| The named Director, or both candidates | Finish the local preparation, explain the limit and stop at that step. Do not replace the model |
| Technical recovery | Report the error with what is already known |

## Blind roles

Compared candidates and the Audience give useful answers when they start fresh. Use a new session for each, and never give the Audience a session that worked on a Pilot.

- Both candidates receive the same neutral Brief, one shared event, the same unchanged [directing guide](directing.md), the same editing actions and separate output folders. Match the source versions, permitted picture and sound windows, sample times, transcripts and level information. If one lacks an input, use the common evidence for both. Preserve recorded sound in the rendered cuts.
- The Audience receives only samples from the assigned full preview, their preview times, permitted sound evidence and a short description of the intended viewer. Exclude source names, original footage, internal paths, production notes, edits and directing instructions.
- Leave out other candidates' work, model names, the Director's identity, user comments, earlier impressions and personal taste notes. The Audience also gets no Story or edit decisions.
- Use neutral file and Task names, and avoid links that lead back to a folder with excluded material.
- [Project graphics](#project-graphics) open after approval 1 in a comparison, so both candidates cut with the same basic tools.

Sessions share one workspace, so this arrangement keeps the Pilots anonymous for the user but does not enforce separation. Do not claim more than that.

## Project graphics

Use this section when the Workshop guide offers graphics, caption styles or scene effects. The guide lists engines, materials, effects and limits. A named Director may use them from the Pilot, and the chosen Director of a comparison after approval 1. They add no role, session, permission step or approval.

- **Choose.** Start from what the scene needs. Adopting, changing, drawing something new and leaving out an optional effect are equal choices, and they belong to the Director.
- **Make.** The Director writes the source in its own edit folder. New code runs only in the project's offline render VM, which installs and downloads nothing and opens no URL. If that VM is missing, new graphics are unavailable. Do not run the code in the Workshop or a model session instead.
- **Words.** Dialogue and place names stay with the Workshop's own captions and titles, which keep their text and timing. A drawing never replaces them.
- **Layers.** A blur the user asked for stays in force through the whole effect. An effect never moves dialogue or adds sound.

If an optional effect, engine or license is missing, return the choice to the Director. If an effect the user requires cannot be made, or loses track of its subject, report the range and the reason and let the user decide.

### Directing with graphics

Copy the list below into the packet of a Director who may use project graphics. The shared [directing guide](directing.md) does not cover this subject, so both compared candidates can receive that guide unchanged.

- Look at the footage first. An optional graphic or effect earns its place only when the cut, the pause and the sound cannot do the same job. Many scenes need none.
- Use only the actions and materials the project offers.
- Choosing a technique, changing one, drawing something new and leaving out an optional one are equal choices.
- Start from a line, a gesture, a reaction or a cut, so the movement answers something in the scene.
- Inspect the edited samples and speech timing before and after. If it hides a face, an action or a word, move or change it and inspect the join again. An optional one can also come out.
- Put spoken words in captions and place names in titles. Do not draw dialogue, a private name or a quote into a picture.
- Give a single caption its own look only when the moment asks for it.
- When two angles share the frame, follow one conversation. Suggest that they are simultaneous only when a shared sound or action shows it.
- An effect never uncovers a face the user asked to hide, changes what happened or adds sound.
- Use a template, font or image only when its license allows this use. If that is unclear, do not use it, and ask.
- Never drop or replace an effect the user requires. If it cannot be made, loses track of its subject or harms the scene, report the range and the reason, and wait for the user's decision on it.

### Reuse and withdrawal of graphics

What a Director makes stays in that film by default. Saving it for another film is a separate user decision that names the source and the allowed use. Approval 3 does not include it. A saved template holds adjustable source with its rights and dependencies, and no footage, transcript, dialogue, real place name or preview.

## Limits

| Item | Starting limit |
|---|---|
| Close look | Only ranges the Scout held back, up to 10% of the footage covered by Discover |
| Pilot | One per candidate |
| Audience review | One |
| Retry after a confirmed tool error | One, after the cause is fixed. If it fails again, tell the user |
| Total tokens and paid amount | Set by the user. Paid amount starts at 0 |

When a limit is reached, stop only that additional work. If the user set a total token or paid limit, hold a new call when it may cross the limit or when required usage cannot be measured.

## Partial work and failure

| State | Response |
|---|---|
| Partial result | Keep it, name the missing range and hold only the work that depends on it |
| Confirmed failure | Keep every good file and the edit. Fix the cause and resume from the failed job |
| No signal or unclear state | Treat it as unknown. Use the installed recovery guide and avoid duplicate work |
| Codec or render blockage | Technical recovery may read the sanitized error and suggest a fix. It does not receive media, edit the film or write code |

Describe a failure precisely with its step, tool, source ID, range and error code or message. Remove secrets, account details and personal information before that text enters a report, packet, record or log. If an error exposes a secret, state only its kind and where it appeared.

Keep personal taste, source media, conversations, faces and locations inside the video project. Do not copy them into this Skill or its repository.

## Delivery

The default deliverable is a video at the requested resolution. Include CapCut projects, SRT files or portable packages only when both the user's request and the Workshop support them. An editing project may contain unmasked media, hidden clips and local paths, so tell the user before they pass it on.

State which final file was made and what remains unconfirmed. Do not close the film while a required deliverable is missing.

## Protected projects

**Resume only.** This part applies to a Run that already records contract 1.0, 1.1, 1.2 or 1.3. Never create a new film with it. Where it differs from the sections above, it wins for that Run.

The Run keeps its original Skill version, workflow, contract, engine, isolation rules, permissions and records. Contract 1.3 pairs with engine 5 and records `mode` as `protected` or `personal`. Contracts 1.0 to 1.2 have no `mode`, and all their protected Runs follow the rules for Protected mode. Reject missing, unknown or mixed modes under 1.3. Never switch modes or add one.

Use the original viewing rules and released copies throughout. Never use the 1.4 observation requests or count samples, text or levels toward required playback. Hold work and approvals that need picture or sound the role cannot play.

### Personal

Only for a 1.3 Run in which the user chose Personal for their own footage on a trusted device and accepted its risks. The shared account can expose originals, private records and other roles' work. Neither file boundaries nor network destinations are enforced, and recall of material already sent is uncertain. Never create `private/boundary.json` for Personal.

Only the local Workshop processes originals. The Coordinator may invoke approved local CLI actions by ID and receive IDs, states and sanitized errors. Use [Personal handoff](handoff.md#personal-handoff) for permission and delivery. Nobody may answer a user's confirmation for them. Never claim enforced blindness or independent viewing.

### Access boundary

A worker started with `--worktree current` may be able to open more than its packet. Neither that option nor written instructions isolate it. Protected mode needs an enforced boundary for every role. An earlier Run without a contract needs one for every blind role and every request confined to named folders. If the environment cannot hold a required boundary, stop before media access and explain the exposure.

### Protected boundary

Every model session in **Protected mode** works behind an enforced technical boundary, whether or not its role is blind.

| Who | Can open |
|---|---|
| Model session | Its own request and packet, the copies, notes and edits released to it, its output folder and the Run records it writes |
| Local Workshop and the user only | Originals, `input/`, `cache/`, all of `private/`, original names and paths, and any file not released to that session |
| Isolated renderer, when the project offers graphics | The source of one request, the approved local runtime, fonts and kit, and one empty temporary output |

- Permitted inputs are read-only. A session writes only to its assigned output and records. No session loads personal instructions, Skills or tools that the user has not allowed for that role.
- The approved model connection is the only outbound exception, and it reaches only its approved destination. A session's tools, the renderer and the Workshop have no outbound access at all.
- A model session asks for a Workshop action by ID. The action runs outside that session's access and returns IDs, versions, states and sanitized errors, never an original name, path or private record.
- Only the user and the local Workshop inspect originals. When a copy leaves a question open, the user looks in the Workshop's local review and returns the decision without the private detail.
- The boundary holds through Pilot, Review, every follow-up and handoff, Resume and Master. If the environment cannot enforce it for a role, block that role before any media access. The user's permission does not replace the boundary.

### Evidence for the boundary

In Protected mode, work continues only when every condition below is confirmed for the whole route. A refusal, an open question and a condition nobody can confirm all block it.

| Condition | What people confirm |
|---|---|
| Permission | The user has allowed the source range, each role and model on the route, and the purpose and limits for picture, sound and copies |
| Files | The user and the operator have read the actual isolation settings of every role. No path leads to another role's work, the host home folder, originals, analysis or personal Skills |
| Network | The actual VM or host policy lets only the approved model connection out, and only to its approved destination |
| Continuity | Orca can start the requested model and effort inside that boundary and return to the same Director session there |
| Tools | Every required engine is already on the device and its license allows this use |

- People gather this by reading the real settings. Do not simulate it, start a trial Task, attempt a forbidden access or write a script to produce it. An instruction, a worker option, consent or an empty transfer log is not evidence.
- Only the user writes `private/boundary.json`, and no model session reads it. The Coordinator learns only whether the route is cleared.
- Confirm again when a role or session changes and just before each follow-up. If a condition stops holding, stop that role and withdraw the copies it received.

### Releases

A release lets one recipient use one exact protected copy. The Workshop makes the copy on the device, records the release and places the copy in that recipient's packet folder. It fixes the source version, hash and ranges, the recipient's role, model, session and purpose, the faces and voices allowed, and the delivered file.

- Any change to a part needs another release. Approval 1 does not extend a candidate's release to the rest of the footage.
- If Orca reports a different model or a fresh session, the release does not carry over. Revoke it and stop that role.
- Releases cover proxies, range views, stills, sound, transcripts, notes, Pilots, neutral copies, previews, Masters and packet copies. A derived file never exceeds the permission of its inputs.
- A render with a newly drawn graphic goes to another model session only after the user has looked at it locally.
- Each delivery or reuse of a Master needs current permission for that exact file, recipient and purpose. Approvals 2 and 3 do not supply it. The user may watch the file locally without one.
- Permission to show a face does not cover a voice, a document or another person in the same shot.
- Read the current state just before delivery and before reusing a copy or cached file. Hold a range while its protection is uncertain. Pause delivery when a protected face, voice, location, document or name remains without permission.

### Revocation and exposure

A revocation takes effect at once and overrides earlier releases, approvals and cache entries. If protected material reached a recipient, follow this order.

1. Stop delivery, approval and publication of the affected files. Revoke the release and quarantine the copies and derived files.
2. Have the Workshop record the file hash, range, role, model, delivery time and what has been confirmed so far.
3. Tell the user at once without repeating the sensitive detail. Say that recall of material already sent cannot be guaranteed. Delete files or contact an outside service only on the user's instruction.
4. Return to the earliest affected stage. Any extra model call stays within the current permission and budget.

| What was affected | Continue from |
|---|---|
| Discover | New protected copies and release scope, then updated notes |
| Pilot | A new Pilot under the same protected conditions, then approval 1 |
| A graphic or the material it uses | A new Pilot or revision with the graphic made again, then the approval for that stage. An optional graphic may be left out instead |
| Edit or any later stage | A new revision, then approval 2 |
| Direction of the film | Approval 1 |

### Graphics in earlier Runs

Contracts 1.2 and 1.3 offer graphics only through [Workshop requests](handoff.md#workshop-requests), and the packet names the permitted actions and catalog scope. Keep graphics closed to compared candidates and the Audience, and do not mention them there. Never reveal catalog entries a session cannot use. The user carries the request bundle into a separate render VM and the result out. Every layer needs edit permission, including a shot hidden behind another. A retired item cannot be chosen for new work. A revoked item also blocks every revision that used it, any reuse and the Master.
