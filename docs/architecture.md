# What Film Flow does on its own

**English** · [한국어](architecture.ko.md) · [Film Flow](../README.md) · [Explore the guides](README.md) · v1.7.0

Film Flow defines the sequence of work and the roles. Orca connects sessions. Film Me’s Workshop reads footage and renders on the Mac. Start a new film only in a workspace that meets the [setup requirements](setup.md).

## Who handles each step?

| Owner | Work | Handoff |
|---|---|---|
| Film Flow and Orca | The Coordinator binds scopes to actual sessions and locates interrupted work. | Instructions, authorized ranges and time remaining |
| Film Me Workshop | Read originals locally and prepare picture and sound by interval. | Ordered sheets, individual frames, permitted transcripts and levels, missing intervals |
| Two Directors, then the selected Director | Cut the same event independently. The selected Director edits the full film in the same session. | Edit list, decisions and times to inspect |
| Coordinator and Workshop | Check masks on the actual picture and render adopted edits. | Two Pilots, a feedback cut, an approval bundle and a Master |

Required material may reach permitted model sessions. Output masks do not anonymize source samples. Record [what was observed](observation.md) and [what needs review on a revision](recovery.md).

<a id="inside-the-skill"></a>

## Inside the Skill Package

[SKILL.md](../skills/film-flow/SKILL.md) defines entry conditions and assignments. The seven files also include `agents/openai.yaml`, `LICENSE` and four references.

| Task | Reference |
|---|---|
| From the first request to final acceptance | [stages.md](../skills/film-flow/references/stages.md) |
| Assignments, source ranges, edits and decisions | [handoff.md](../skills/film-flow/references/handoff.md) |
| Shot selection, pacing and effects | [directing.md](../skills/film-flow/references/directing.md) |
| Session access and error recovery | [capabilities.md](../skills/film-flow/references/capabilities.md) |

<a id="responsibilities"></a>
<a id="follow-one-cut"></a>
<a id="where-work-lives"></a>

## Boundary Between Directing and Execution

1. The Coordinator records source limits and gives both Directors the same event and key moments.
2. Each Director edits independently. Workshop matches source versions and assigned ranges and prepares two anonymous copies with a moment chart.
3. The user chooses the pacing and individual treatments. The selected Director continues the film in the same session.
4. Collect feedback on the full `balanced` cut. Approve the `conform` film together with its details. Freeze the edit and masks for the Master, then deliver the actual file for acceptance.

Orca sessions can share a filesystem. Stop before starting a project that requires enforced isolation. [Resume existing films](recovery.md) on their original contracts.

<a id="resume-only-film-me-contracts-1013"></a>

## Working policy

Neither project adds validation or test code, including temporary scripts. Report errors with the affected intervals. Judge pacing and sound only from material people actually watched or heard.

## Keep reading

[Working with Film Me](film-me.md) · [Operating skills](skills.md) · [Inside Workshop](https://github.com/soom-kang/film-me/blob/v1.7.0/docs/architecture.md)

## Contract 1.6

Bind the owner, thread and model in both the founding seal and ledger. Keep source plan revisions separate from file playback records. [Integration](../skills/film-flow/SKILL.md)
