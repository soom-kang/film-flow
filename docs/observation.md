# What did the session see or hear?

**English** · [한국어](observation.ko.md) · [Film Flow](../README.md) · [Explore the guides](README.md) · v1.10.0

A session can report images it opened, text it read and sound an authorized tool actually returned. A file on disk or an entry in a model catalog cannot establish playback or listening.

<a id="story-scope"></a>

## Listening in 1.10.0

For 1.9 local selective sources, share samples for both Pilots and survey remaining files after selection. Use creative_ref for inferred intent on synchronous candidate exchanges and keep creative text separate from confirmed quotations. Mark discretionary repeat observations with --revisit EVENT --reason cut or --reason quote. For `full`, hear the entire scope before editing.

### Existing 1.5.7 films

Hear the entire assigned event for Pilot-only work, or all permitted audio before editing a full-film request. When expanding to a full film, retain valid listening and hear the remaining scope through its end. Distinguish short tails, empty transcripts and unsupported tracks.

One authorized listener hears consecutive intervals per source and records actual returned spans and observations. File creation, a launched player and levels cannot establish hearing. Sending audio requires separate permission. Keep WAV out of Pilot Director and Opus assignments. Hold dependent editing until the Coordinator confirms a ready `listen_status`. Keep the existing procedure for 1.5.6.

## Evidence by input type

Each `observe` call uses one clock (`--source` original, `--edit` working edit, or `--preview` full preview time) over half-open `[start, end)` ms up to 30 seconds. Picture defaults to 1 fps (1–24 integer fps, max 48 images), splitting 5 seconds at 12 fps into 4 seconds and 1 second. Picture and sound limits stay separate. User chat sound exclusions block levels, transcripts, and WAV copies.

| Input | Supported claims | Left open |
|---|---|---|
| Picture (`picture.frames`) | Visual state at `at_ms` (source PTS, `null` for photos) and sample timing (1–2 fps events, 5–12 fps reactions, 24 fps briefly for fast cuts). | Continuous playback, gaps, and single-frame motion. |
| Sound levels (`--sound`) | Loudness timing per 100 ms `rms_dbfs` block (`null` means all zero). | Words, tone, voice quality, noise, overlap, and mix. |
| Transcript (`--sound --transcribe`) | Local Korean `text` and `words` for that interval, never full-source. | Silence (empty `ok` never proves silence) and tone. |
| Direct audio (`--sound --audio`) | Tone, voice quality, noise, overlap, and mix via stereo WAV for Scout, Close look, Astra full edits, and Astra Audience when recorded `audio_tool` returns sound. | No WAV for initial owner, Pilot or micro work, or Opus. |

Astra uses an image tool such as `view_image`. Opus uses `Read` without direct listening. Both inspect Workshop images in order. Gemini uses only returned samples and audio without assuming fine seeking, fps or tracks.

For v8 start with one `observe --overview` window or use `survey` for up to 12 windows of assigned sources or the Director's own edit. Find events with ordered sheets and brief speech and level summaries. Open individual samples and word timing around cuts, expressions, line endings and masks. Continue the same request with its `cursor` and `next_offset`. Sample closer for short or ambiguous reactions. The same Director can compare a newly issued track's `content_id` with their own previous observations. Record coverage and decisions with current evidence.

Use `survey --assigned --compact` to visit explicit grants in order or `--sources` for a subset. Keep `skipped` even if the first page fails. Check track status. If no tracks qualify, `survey_stopped` lists all skipped sources. Read each row using `columns`. Under the assignment open `observations/<id>/sheet.jpg` when the picture count exceeds `referenced`. Find exact times, references and PNG names in `observation.json`. Only a source observation supplies an evidence ID. If interrupted, check `completed` and the failed `offset` before resuming the same cursor. Workshop checks the published folder and receipt together. Do not remove either.

For source sheets the selected balanced Director can use `--seen` for up to 48 inspections from the same task and `--changes` for the latest matching adopted base. The time index narrows the search. Only tiles matching source revision, PTS and PNG content are omitted. Check prior notes, reopen unclear frames and record current evidence and decisions. With `survey --edit --compact`, check the page's mask state. Simple shots compose only the sampled frames. `--sound` gives pre-encode mix evidence. Keep detailed cut and delivery checks.

## Avoiding repeated work

For `replan_required:true`, discard the cursor and recheck the assignment and limits. For `phase:page_check` under unchanged conditions, reopen at `page_offset` after repair.

Use only options in the paired Workshop's specification. The owner and Audience can start with `observe --overview`. The selected Director can use `survey --compact --compare` when revisiting material. Compare pictures and sound separately. Unchanged, previously covered transcripts can reference an earlier receipt with `same_as`. Record current evidence and open the detailed result if uncertain.

Report persistent sound gaps before editing. Only an explicit user exclusion can narrow a live initial assignment through [the sound-tail procedure](../skills/film-flow/references/handoff.md#sound-tails). Reissue only affected requests. For a progress question, `coverage --compact` reads adopted records without verifying media. Preserve full coverage, every frame of manual mask review and actual file checks.

## Checking coverage in v8

The Coordinator reconciles the original request using `coverage --run ID`. Keep unreadable permitted files, photos and sound-only material in scope. Remove only user exclusions with reasons. Revisit changed source intervals on their new revisions.

Scout and Close look record source revision, track, actual times, observation IDs and gaps in their assigned `coverage.json`. The selected Director links keep or drop decisions and reasons to those range IDs. Look at the beginning, middle, end and changes in scenery. Follow dialogue and reactions from context through outcome. Seek denser samples or permitted continuous playback for missed movements.

| Status | Next step |
|---|---|
| `blocked` | A file, required sound or permitted route is missing. Hold the affected input until restored or the user resolves the scope |
| `review` | A permitted range, another authorized role or user listening can still settle an open judgment |
| `ready` | Discovery and Director decisions reconcile. Check effects and masking in the actual full cut separately |

The Coordinator [checks actual output cues](../skills/film-flow/references/handoff.md#required-sound-in-the-actual-output) by authorized listening or a timed waveform or frequency comparison between the decoded file and cleared asset. Levels or player launch alone are insufficient. When a technical match establishes identity and timing and only taste remains, record `technical` and `listen_pending` with the time and reason. Withhold file and path for unresolved dialogue meaning, a required cue or required listening. Distinguish an absent track from extraction failure, empty transcripts and unheard audio. Do not recover excluded sound from transcripts or caches.

When speech stops, look for a change in expression, travel direction, a wide view or a small action. The Director checks each [diary line](directing.md#diary) against its source and context. Inspect entry, settled reading time, exit and the next view in the actual file. Read at normal speed where possible. Report stills as samples. If time to read remains uncertain, trim the text or hold the shot longer and check again.

## Delayed laugh example

If the transcript says “Shall we go now?” and a later frame shows someone smiling, record those observations separately. The laugh and tone remain unconfirmed without direct listening. If overlapping voices could change the meaning, resolve that interval through an authorized listening route. Existing v7 films follow their original observation rules.

## Keep reading

[Roles, models and effort](../skills/film-flow/SKILL.md#roles-and-models) · [Inputs each session can open](https://github.com/soom-kang/film-me/blob/v1.7.0/docs/models.md) · [Reading observations](https://github.com/soom-kang/film-me/blob/v1.7.0/docs/observation.md) · [Moment notes](https://github.com/soom-kang/film-me/blob/v1.7.0/style/MOMENT.md)

## Contract 1.6

Transcripts and levels guide editing. Record actual local playback separately. Count only issued audio with matched returns and listening notes as verified AI hearing. [Integration](../skills/film-flow/SKILL.md)
