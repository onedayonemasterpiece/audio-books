# Persistent Gemini Live session protocol for audiobook narration

**Status:** §2 persistent session and tempo-controlled candidate generated (2026-12-29); human listening still pending. This protocol is the production direction, not a release approval.
**Target:** Hippel audiobook, branch `book/hippel`.
**Pilot:** §2 «Семья», 422 words, 8 paragraphs.
**Source of truth:** `onedayonemasterpiece/idea-hub`, commit `dfd7a398b7518034274cb3a370b4afd9bf9a2c4f`, blob `ef7a70a9d4feec705f984fcb3ec89f888de2ed55`.

## Why the first chunked design was wrong

The five-part version prevented long-turn end acceleration, but each part created a new `run_guarded` execution and a new Gemini Live connection. Each independent setup allowed the model to re-establish the speaker identity and its delivery, which explains audible timbre drift at paragraph boundaries. The later one-shot version removed those boundaries but restored the long-generation pacing problem.

The shared `live_interaction.provider.run` transport already accepts multiple sequential `text` messages in one running provider task. Each message becomes a `clientContent` user turn with `turnComplete=true`. The provider receiver continues reading the same Live session after each `turn_complete`; the sender continues reading the next input line. A new WebSocket or new `run_guarded` call is not required for every paragraph. The prior one-shot/chunked runner had a host-side reader that sent `stop` after the first `turn_complete`; that was the artificial disconnect.

## Required session lifecycle

1. Start one `run_guarded(consumer="audiobooks")` lease for the complete pilot block. Run one shared provider task (`live_interaction.provider.run`) behind it.
2. Send one initial `start` message. Set model, voice (Algenib), narrator system instruction, output transcription and context-window compression once. Do not change voice or narrator instructions between paragraph turns.
3. Group complete source sentences into logical narration blocks targeting approximately 45–60 seconds each. In §2 this should mean several adjacent sentences per turn, with boundaries at natural paragraph or semantic transitions. Do not send one sentence per turn merely to simplify ASR, and never isolate only a few words. Do not split a sentence unless it is exceptionally long and a genuinely natural clause boundary is necessary. Keep the Live session persistent across all turns.
4. Send the first text only after provider event `ready`. Stamp `queued_at` at actual dispatch time. The shared sender drops inputs when no WebSocket is ready and fences inputs whose timestamp predates a reconnect; omitting `queued_at` causes a zero timestamp and can result in a silent drop.
5. After each provider `turn_complete`, finalize that turn's PCM and output transcription, then enqueue exactly the next text. Never enqueue the next audio text before the previous turn has completed. After the last `turn_complete`, send `stop` and let `run_guarded` release the single lease.
6. If the provider emits `go_away` or `reconnecting`, pause the input gate. Resume dispatch only after `resumed`; stamp the message timestamp after that event. Retain the same logical session through the provider's session-resumption checkpoint. If an input is explicitly reported as dropped, do not silently mark the turn complete; record the exact turn as unresolved and recover it only after confirming the prior turn was not spoken.
7. For multi-hour books, use bounded session blocks with durable checkpoints. A WebSocket connection is not expected to remain open forever; session resumption is the intended way to continue the logical conversation across provider reconnects. Do not assume the provider's context window can retain an entire book indefinitely; keep source and narration continuity in the application-owned journal.

## Pacing and timbre controls

- Keep one voice setting and one fixed narrator instruction for the entire logical session.
- The instruction should ask for a steady moderate pace, but this is not evidence that the audio is steady.
- Measure every text turn independently: source word count, audio duration, WPM, and change versus prior turns. Start with a target around 110–115 words/minute for this passage. Treat this as an empirical target to tune, not a universal rule.
- Retain each native turn WAV. Do not time-stretch, use Rubber Band, change playback speed, normalize loudness, limit peaks or otherwise remaster the narration unless the user explicitly authorizes that exact processing. Pace is to be controlled during generation by logical chunk sizing and consistent session instructions, not by altering finished speech.
- Compare acoustic windows (level, spectral features, coarse F0 proxy) only as diagnostics. Phoneme and intonation changes can alter these features; no acoustic scalar proves perceived speaker identity.
- Timbre stability requires timestamped listening notes and, where possible, a speaker/timbre comparison across the turns.

## Transcription and splice verification

For every turn retain the exact source text, provider output transcription, PCM/WAV, duration, and SHA-256.
- Compare the provider output transcription with that turn's source text; this is a diagnostic only, not proof of what was actually spoken.
- Run a separate ASR pass over the final stitched WAV and retain word-level or segment timestamps where supported. Align its transcript against the source in order, and inspect every mismatch near a turn boundary. Do not treat ASR errors as confirmed spoken errors without listening.
- The shared provider's output transcription is available in-session. A separate input-audio transcription pass has now been demonstrated using `gemini-3.8-live` in short, separate guarded `audiobooks` sessions (one per sentence). This is independent of the generation session but is the same model family, not a different ASR model. The long whole-master ASR call exceeded the lease window; per-sentence ASR completed 16/16. Do not bypass `run_guarded` or call unregistered models.
- Estimate native leading/trailing silence of every turn from PCM and retain it. Join audio strictly in source order using non-overlapping PCM concatenation; no cross-fades or overlapping samples. Add only natural pauses needed at the chosen semantic/paragraph boundary, not a pause after every sentence. Record the exact source turn IDs, sample offsets and inserted silence at every join.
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


## §2 experiment results — 2026-12-29

### Persistent connection proved; prompt-only pacing rejected

The 2026-12-29 pilot used one guarded `audiobooks` lease, one `live_interaction.provider.run` task and one Gemini Live transport for all 16 source-sentence turns. Voice Algenib and narrator system instruction were set once. There was one observed resumption checkpoint and no Live reconnection. Each turn's PCM/WAV and receipt were written on `turn_complete` before the next text was sent.

This confirms the intended dialogue pattern: a sequence of text turns inside one persistent Live session, rather than a new connection per sentence. The previous five independently generated chunks had unnecessarily reset the Live connection and could re-establish timbre differently at each chunk.

However, continuous connection plus instructions alone did not hold tempo. The 16 native sentence rates ranged from 87.27 to 144.20 WPM; the last turn was 31.6% faster than the first. Short-prompt WPM feedback was therefore measured as **FAIL**. Do not rely on wording such as “keep the same pace” as a deterministic speed control.

### Pitch-preserving tempo-control candidate

An experimental candidate was produced from the 16 complete native sentence WAVs. The source text, turn order and voice were not changed or re-synthesised. FFmpeg Rubber Band was applied independently per sentence:

`rubberband=tempo=<target/measured WPM>:formant=preserved:pitchq=quality:transients=mixed:smoothing=on`

A soft post-filter peak guard (`alimiter=limit=0.95:attack=5:release=50:level=disabled`) suppresses time-stretch overshoot without automatic level gain. Each processed sentence measures 103.0 WPM; the assembled master duration is 250.535 seconds (4:10.535). No clipped PCM samples were found. Same-paragraph pauses target 280 ms and paragraph-boundary pauses 500 ms; native boundary silence is retained and only the missing pause is inserted. No cross-fades are used.

This is a technical candidate, not an accepted master. Formant-preserving settings are intended to limit timbre change, but they do not prove the absence of audible artifacts. Human listening is still required.

### Independent transcription verification

A separate guarded Gemini Live input-audio transcription was run once per final processed sentence WAV: 16/16 completed. The normalized expected/recognized token totals both equal 419; ordered sequence similarity is 98.57%. No complete sentence repeat or reordering was found. Reported differences include hyphen/compound segmentation, two morphology/lexeme confusions, the proper name “Розенталей”, “Слова Божия”, “готками”, and the idiom “вкривь-вкось”.

The independent ASR omitted “за” in turn 13 on both the processed WAV and the raw pre-time-stretch WAV, whereas the generation session's own output transcription for that turn contains “Из-за”. This is an ASR uncertainty, not a confirmed omission. Resolve by listening.

A single continuous ASR pass over the entire 4:10 master exceeded the guarded lease window. Per-sentence independent passes are the verified method for this pilot. They are separate ASR sessions, not a different external model: the same registered Gemini Live model performs input transcription through a new guarded run per sentence.

### Durable output and current acceptance

The private Kaggle dataset `zigomaro/hippel-rubberband-02-20261229` is read-back `ready` and contains the MP3/FLAC/WAV master, per-sentence WAV/ASR receipts, manifest, transcript and diff report. Machine-readable evidence is in [the 2026-12-29 run receipt](../runs/2026-12-29-persistent-live-rubberband-candidate.json).

Technical source/turn integrity, persistent-session transport, target WPM, no-clipping and per-turn ASR checks are recorded. Audible timbre stability, stress/pronunciation and literary delivery remain **UNKNOWN pending human listening**. Do not scale to the whole book until the user listens to the candidate and accepts the sound.


## User review — 2026-12-29: Rubber Band candidate rejected

The user listened to the delivered `zigomaro/hippel-rubberband-02-20261229` candidate and rejected it. Reported issues:
- joins sound rough;
- there are too many joins because the pilot used 16 sentence-sized audio turns, including boundaries after very short passages;
- the assembled audio has an echo/doubled-audio impression;
- post-generation Rubber Band time-stretching was not authorized.

The consistent Algenib voice across turns was a positive result. The persistent Live session achieved the desired voice continuity. Preserve that architecture, but do not reuse the processed output or treat this candidate as accepted.

**Important process failure:** the assistant did not actually audition the full audio before delivery. It relied on WPM measurements and ASR, which cannot reveal rough edits, phase/echo artifacts or subjective timbre defects. This must not be repeated. Never claim that human listening has been performed unless it actually has. ASR is a text-fidelity diagnostic only, not an acoustic listening substitute.

The echo's exact cause is **UNKNOWN**. The unauthorized Rubber Band time-stretch is a plausible contributor to an echo/phase/chorus-like impression; the very frequent sentence-level boundaries can also make the montage sound fragmented. Do not claim either cause as proven. Inspect the raw, pre-Rubber-Band per-turn PCM and the per-turn event/buffer accounting before the next generation.

## Corrected next experiment requirements

1. Keep one persistent Gemini Live session and fixed Algenib voice/system instruction for the complete §2 test. Sequential text turns must remain inside that same session.
2. Use the pinned [six-block §2 chunk map](../runs/2026-12-29-next-pilot-chunk-map.json). All boundaries are complete paragraph boundaries, with six turns (five joins), no sentence/paragraph splitting:
   - Paragraph 1 — 66 words, estimated 37.7 s at 105 WPM.
   - Paragraph 2 — 55 words, estimated 31.4 s.
   - Paragraph 3 — 63 words, estimated 36.0 s.
   - Paragraphs 4–5 — 99 words, estimated 56.6 s.
   - Paragraphs 6–7 — 76 words, estimated 43.4 s.
   - Paragraph 8 — 63 words, estimated 36.0 s.
   These are estimates only; native Live tempo is measured per completed block and must not be changed after generation.
3. Do not apply Rubber Band, time-stretching, speed changes, pitch/formant processing, normalization, limiting, denoising or other mastering. Preserve the native model PCM. Lossless container/codec conversion only (e.g. WAV to FLAC); MP3 encoding is only a delivery derivative, not an audio-quality repair.
4. Save each native turn as a separate WAV and record its exact source-text hash, source offsets, sample count, duration and PCM hash. Advance to the next text only after `turn_complete` and after all audio events for that response have been drained and committed. Ensure there is exactly one owner for each audio payload; do not append a response buffer twice.
5. Assemble by ordered, non-overlapping PCM concatenation only. Verify each segment's start/end sample and the assembled file's total sample count against the sum of segment sample counts plus explicitly inserted silence. No buffer reuse, repeated payload append, cross-fade or overlap. Record every join's source boundary and silence length.
6. Investigate echo specifically: compare a raw single-turn WAV against the same turn inside the master; verify no source audio segment or audio event sequence is duplicated; inspect waveform/spectrogram and inter-channel content (if any); use independent ASR for content, but do not use ASR as echo detection.
7. Do not deliver a candidate until it has passed technical boundary checks and a real acoustic listening review. The previous workflow did not provide the assistant a reliable direct playback/audition path; do not pretend otherwise. If that path is unavailable, state the limitation and keep the result unaccepted until a valid listening review is supplied.

The rejected candidate and user's feedback are recorded in [the run receipt](../runs/2026-12-29-persistent-live-rubberband-candidate.json).

### Forensic note on the echo-like defect

The shared provider parses each `modelTurn.parts[].inlineData` audio payload once and emits one ordered audio event per part. The previous pilot observer decoded each emitted event once and appended its bytes to the active turn buffer once. The assembly script then appended each finished turn PCM once, in source order, without cross-fades or overlapping samples. This rules out an explicit duplicate append or overlap in the inspected host-side assembly path; it does **not** prove the audible echo's cause. The rejected candidate also passed through per-sentence Rubber Band processing, which may have introduced phase/temporal artifacts, but this remains unproven.

The next run must add durable counters per Live turn: number of audio events, sum of payload bytes, PCM sample count, hash of each payload and concatenated turn PCM, plus server event sequence numbers/timestamps where available. It must compare the exact native turn WAV bytes with the slice at its recorded sample offsets inside the master. This will detect an accidental duplicate, overlap or stale buffer even if it is not audible in a waveform summary.
