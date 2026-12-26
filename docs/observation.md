# What did the session see or hear?

**English** · [한국어](observation.ko.md) · [Film Flow](../README.md) · [Explore the guides](README.md) · v1.5.0

A session can report images it opened, text it read and sound an authorized tool actually returned. A file on disk or an entry in a model catalog cannot establish playback or listening.

## Evidence by input type

Each `observe` call uses one clock (`--source` original, `--edit` working edit, or `--preview` full preview time) over half-open `[start, end)` ms up to 30 seconds. Picture defaults to 1 fps (1–24 integer fps, max 48 images), splitting 5 seconds at 12 fps into 4 seconds and 1 second. Picture and sound limits stay separate. User chat sound exclusions block levels, transcripts, and WAV copies.

| Input | Supported claims | Left open |
|---|---|---|
| Picture (`picture.frames`) | Visual state at `at_ms` (source PTS, `null` for photos) and sample timing (1–2 fps events, 5–12 fps reactions, 24 fps briefly for fast cuts). | Continuous playback, gaps, and single-frame motion. |
| Sound levels (`--sound`) | Loudness timing per 100 ms `rms_dbfs` block (`null` means all zero). | Words, tone, voice quality, noise, overlap, and mix. |
| Transcript (`--sound --transcribe`) | Local Korean `text` and `words` for that interval, never full-source. | Silence (empty `ok` never proves silence) and tone. |
| Direct audio (`--sound --audio`) | Tone, voice quality, noise, overlap, and mix via stereo WAV for Scout, Close look, Astra full edits, and Astra Audience when recorded `audio_tool` returns sound. | No WAV for initial owner, Pilot or micro work, or Opus. |

Astra views ordered images (such as `view_image`) with text. Opus opens individual images via `Read` in short windows without direct audio. Gemini uses only returned samples and audio without assuming fine seeking, fps, or tracks.

## Checking coverage in v8

The Coordinator reconciles the original request using `coverage --run ID`. Keep unreadable permitted files, photos and sound-only material in scope. Remove only user exclusions with reasons. Revisit changed source intervals on their new revisions.

Scout and Close look record source revision, track, actual times, observation IDs and gaps in their assigned `coverage.json`. The selected Director links keep or drop decisions and reasons to those range IDs. Look at the beginning, middle, end and changes in scenery. Follow dialogue and reactions from context through outcome. Seek denser samples or permitted continuous playback for missed movements.

| Status | Next step |
|---|---|
| `blocked` | A file, required sound or permitted route is missing. Hold the affected input until restored or the user resolves the scope |
| `review` | A permitted range, another authorized role or user listening can still settle an open judgment |
| `ready` | Discovery and Director decisions reconcile. Check effects and masking in the actual full cut separately |

Use `listen_pending` with the exact time only for a required effect confirmed by the owner in the actual output when mix preference remains. Hold delivery for unclear meaning or a missing required effect. Distinguish an absent track from extraction failure, empty transcripts and unheard audio. Do not recover excluded sound from transcripts or caches.

## Delayed laugh example

If the transcript says “Shall we go now?” and a later frame shows someone smiling, record those observations separately. The laugh and tone remain unconfirmed without direct listening. If overlapping voices could change the meaning, resolve that interval through an authorized listening route. Existing v7 films follow their original observation rules.

## Keep reading

[Roles, models and effort](../skills/film-flow/SKILL.md#roles-and-models) · [Inputs each session can open](https://github.com/soom-kang/film-me/blob/main/docs/models.md) · [Reading observations](https://github.com/soom-kang/film-me/blob/main/docs/observation.md) · [Moment notes](https://github.com/soom-kang/film-me/blob/main/style/MOMENT.md)
