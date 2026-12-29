# Persistent Gemini Live session protocol for audiobook narration

**Status:** implementation experiment in progress (2026-12-29). This protocol is the intended production direction; it is not a release approval.
**Target:** Hippel audiobook, branch `book/hippel`.
**Pilot:** §2 «Семья», 422 words, 8 paragraphs.
**Source of truth:** `onedayonemasterpiece/idea-hub`, commit `dfd7a398b7518034274cb3a370b4afd9bf9a2c4f`, blob `ef7a70a9d4feec705f984fcb3ec89f888de2ed55`.

## Why the first chunked design was wrong

The five-part version prevented long-turn end acceleration, but each part created a new `run_guarded` execution and a new Gemini Live connection. Each independent setup allowed the model to re-establish the speaker identity and its delivery, which explains audible timbre drift at paragraph boundaries. The later one-shot version removed those boundaries but restored the long-generation pacing problem.

The shared `live_interaction.provider.run` transport already accepts multiple sequential `text` messages in one running provider task. Each message becomes a `clientContent` user turn with `turnComplete=true`. The provider receiver continues reading the same Live session after each `turn_complete`; the sender continues reading the next input line. A new WebSocket or new `run_guarded` call is not required for every paragraph. The prior one-shot/chunked runner had a host-side reader that sent `stop` after the first `turn_complete`; that was the artificial disconnect.

## Required session lifecycle

1. Start one `run_guarded(consumer="audiobooks")` lease for the complete pilot block. Run one shared provider task (`live_interaction.provider.run`) behind it.
2. Send one initial `start` message. Set model, voice (Algenib), narrator system instruction, output transcription and context-window compression once. Do not change voice or narrator instructions between paragraph turns.
3. Group whole source paragraphs into bounded text turns. Never split inside a sentence or paragraph. The group size must be small enough that each generated audio turn does not develop the known late-turn acceleration; start with 55–105 words and tune from measured WPM, not intuition.
4. Send the first text only after provider event `ready`. Stamp `queued_at` at actual dispatch time. The shared sender drops inputs when no WebSocket is ready and fences inputs whose timestamp predates a reconnect; omitting `queued_at` causes a zero timestamp and can result in a silent drop.
5. After each provider `turn_complete`, finalize that turn's PCM and output transcription, then enqueue exactly the next text. Never enqueue the next audio text before the previous turn has completed. After the last `turn_complete`, send `stop` and let `run_guarded` release the single lease.
6. If the provider emits `go_away` or `reconnecting`, pause the input gate. Resume dispatch only after `resumed`; stamp the message timestamp after that event. Retain the same logical session through the provider's session-resumption checkpoint. If an input is explicitly reported as dropped, do not silently mark the turn complete; record the exact turn as unresolved and recover it only after confirming the prior turn was not spoken.
7. For multi-hour books, use bounded session blocks with durable checkpoints. A WebSocket connection is not expected to remain open forever; session resumption is the intended way to continue the logical conversation across provider reconnects. Do not assume the provider's context window can retain an entire book indefinitely; keep source and narration continuity in the application-owned journal.

## Pacing and timbre controls

- Keep one voice setting and one fixed narrator instruction for the entire logical session.
- The instruction should ask for a steady moderate pace, but this is not evidence that the audio is steady.
- Measure every text turn independently: source word count, audio duration, WPM, and change versus prior turns. Start with a target around 110–115 words/minute for this passage. Treat this as an empirical target to tune, not a universal rule.
- Retain each native turn WAV. Do not time-stretch or normalize while diagnosing the model's delivery.
- Compare acoustic windows (level, spectral features, coarse F0 proxy) only as diagnostics. Phoneme and intonation changes can alter these features; no acoustic scalar proves perceived speaker identity.
- Timbre stability requires timestamped listening notes and, where possible, a speaker/timbre comparison across the turns.

## Transcription and splice verification

For every turn retain the exact source text, provider output transcription, PCM/WAV, duration, and SHA-256.
- Compare the provider output transcription with that turn's source text; this is a diagnostic only, not proof of what was actually spoken.
- Run a separate ASR pass over the final stitched WAV and retain word-level or segment timestamps where supported. Align its transcript against the source in order, and inspect every mismatch near a turn boundary. Do not treat ASR errors as confirmed spoken errors without listening.
- The current shared provider's output transcription is available in-session. A separate Gemini transcription model is not yet demonstrated under the `audiobooks` resource admission. Do not call an unregistered model or bypass `run_guarded`; obtain model-specific registration and numeric quota policy before using it.
- Estimate the native trailing silence of turn N and leading silence of turn N+1 from PCM. Retain both. Add only the additional silence required to meet a 400–600 ms audible paragraph gap. Never use overlapping cross-fades or a fixed pause that truncates either native boundary.
- Keep the raw turns and the assembled WAV/FLAC/MP3. Record the exact joining method and inserted silence per boundary.
- Acceptance requires no missing/repeated words, no cut phoneme, no unintended overlap, a natural pause, and a completed human listening review. API success or ASR similarity alone is not acceptance.

## Evidence required for each experiment

A run receipt must record:
- source repo/commit/blob and read-aloud script SHA-256;
- runner revision, model, voice, shared provider version/source SHA and resource-control SDK version;
- proof of one `run_guarded` lease and one logical session, plus ready/resumption/reconnect events;
- per-turn source SHA, source word count, output transcription, audio hash, duration and WPM;
- final stitched audio hashes, total duration, boundary silence measurements and inserted gaps;
- per-turn and full-text transcription comparison;
- acoustic diagnostics and timestamped human listening notes;
- explicit PASS/FAIL/UNKNOWN for every required quality dimension.

## Relevant provider references

- [Gemini Live API overview](https://ai.google.dev/gemini-api/docs/live-api)
- [Gemini Live API session resumption](https://ai.google.dev/gemini-api/docs/live-api/session-management)
- [Gemini Live API context compression](https://ai.google.dev/gemini-api/docs/live-api#context-compression)
- [Gemini Live model reference](https://ai.google.dev/gemini-api/docs/models/gemini-live-1)

## Current limitations

This protocol has not yet passed the §2 acceptance gate. In particular, a persistent multi-turn session must still be demonstrated end-to-end, pacing must be measured turn by turn, transcription alignment must be audited, and a human must listen to the complete sample. Do not scale to the whole book until this small pilot passes.
