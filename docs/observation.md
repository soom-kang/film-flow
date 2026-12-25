# What did the session see or hear?

**English** · [한국어](observation.ko.md) · [Film Flow](../README.md) · [Explore the guides](README.md) · v1.4.1

A session can report images it opened, text it read and sound an authorized tool actually returned. A file on disk or an entry in a model catalog cannot establish playback or listening.

![Frames show individual moments. Transcripts and levels provide indirect evidence. Only returned sound supports direct listening.](figures/observation.svg)

[Full size](figures/observation.svg) · [HTML source](figures/observation.html)

## Evidence by input type

Each `observe` call uses one clock (`--source` original, `--edit` working edit, or `--preview` full preview time) over half-open `[start, end)` ms up to 30 seconds. Picture defaults to 1 fps (1–24 integer fps, max 48 images), splitting 5 seconds at 12 fps into 4 seconds and 1 second. Picture and sound limits stay separate. User chat sound exclusions block levels, transcripts, and WAV copies.

| Input | Supported claims | Left open |
|---|---|---|
| Picture (`picture.frames`) | Visual state at `at_ms` (source PTS, `null` for photos) and sample timing (1–2 fps events, 5–12 fps reactions, 24 fps briefly for fast cuts). | Continuous playback, gaps, and single-frame motion. |
| Sound levels (`--sound`) | Loudness timing per 100 ms `rms_dbfs` block (`null` means all zero). | Words, tone, voice quality, noise, overlap, and mix. |
| Transcript (`--sound --transcribe`) | Local Korean `text` and `words` for that interval, never full-source. | Silence (empty `ok` never proves silence) and tone. |
| Direct audio (`--sound --audio`) | Tone, voice quality, noise, overlap, and mix via stereo WAV for Scout, Close look, Astra full edits, and Astra Audience when recorded `audio_tool` returns sound. | No WAV for initial owner, all Pilots, or Opus. |

Astra views ordered images (such as `view_image`) with text. Opus opens individual images via `Read` in short windows without direct audio. Gemini uses only returned samples and audio without assuming fine seeking, fps, or tracks.

## Gaps, statuses, and when to stop

Keep `picture.status`, `sound.status`, and transcript states separate across `ok`, `not_requested`, `no_stream`, `no_frames`, `no_samples`, `unavailable`, and `failed`. Omitted flags, missing tracks, extraction errors, and transcription errors differ from silence. Operator instructions set assigned scope, while user chat sets exclusions and approvals.

- **Tool failure.** Failed extraction adds no group. Fix the cause and retry once on the same valid assignment.
- **Missing evidence.** Check another permitted range. If required scenes, effects, or sound lack proof, report the interval and cause, hold dependent submission and adoption, continuing independent work.
- **Drift or denial.** Stop on changed inputs or assignments, denied permissions (never bypass), or an `unknown` Pilot peer, keeping earlier groups for Coordinator reconciliation.
- **Next step.** Report inspected samples, direct audio status, and open gaps in user chat with the Pilot or full preview for approval.

## Delayed laugh example

On a small shoot without a Director, someone asks "이제 갈까?" ("Shall we go now?") and another person laughs after a pause. The Coordinator inspects `S001` on `[10000, 14000)` at 12 fps (up to 48 frames) with `--sound --transcribe` and no WAV.

A `pilot_only` note in `moments.md` separates the transcribed question, 100 ms `rms_dbfs` shifts, and delayed expression across `at_ms` frames. Motion gaps, laugh sound, and tone stay open for the Pilot preview after the Coordinator assigns Pilot Directors under equal bounds.

## Keep reading

[Roles, models and effort](models.md) · [Inputs each session can open](https://github.com/soom-kang/film-me/blob/main/docs/models.md) · [Reading observations](https://github.com/soom-kang/film-me/blob/main/docs/observation.md) · [Moment notes](https://github.com/soom-kang/film-me/blob/main/style/MOMENT.md)
