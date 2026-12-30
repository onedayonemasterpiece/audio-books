# Production lessons — Hippel audiobook

**Date:** 2026-12-30  
**Canonical branch:** `book/hippel`  
**Status:** operating record for the §§1–3 pilot and the eventual full-book production

## 1. Resolve the requested unit before preparing audio

The owner's request for “three paragraphs” was clarified by context to mean **three consecutive numbered sections** of the book, not three short prose paragraphs and not an abbreviated sample of two already-heard paragraphs.

Current pinned pilot scope:
- §1 «Имя» — 83 words, 1 source paragraph.
- §2 «Семья» — 422 words, 8 source paragraphs.
- §3 «Родословное древо» — 845 words, 15 source paragraphs.
- Total: **1,350 words, 24 source paragraphs**, represented in the current revision by 18 whole-paragraph turns.

At the target 105–112 WPM, expected speech duration is approximately 12.1–12.9 minutes before structural pauses. Never describe a 60-second excerpt as a representative delivery of this scope.

## 2. Source and editorial preparation

Before every new scope:
1. Pin repository, commit, file path, Git blob SHA, raw source-slice SHA-256, and stress-marked script SHA-256.
2. Keep canonical lexical text separate from stress/pronunciation markup. Acute stress marks and formatting may be added, but words, morphology, punctuation and order must remain identical unless a human-approved editorial revision is logged.
3. Review agreement, declension, case government, participle agreement, pronoun antecedents, quotation and parenthesis scope, recurring names, theological/historical terms, numerals and foreign-language phrases.
4. Extend `editorial/CONSISTENCY_LEDGER.md` before freezing the next read-script. Carry all approved decisions forward; unresolved names and pronunciation stay explicitly open-review.
5. Run a lexical-fidelity diff after removing only allowed stress markup/formatting. A changed lexical word creates a new source revision and invalidates affected audio.

The §§1–3 preparation pins:
- Source: `onedayonemasterpiece/idea-hub`, commit `dfd7a398b7518034274cb3a370b4afd9bf9a2c4f`
- Path: `work/hippel-kreuz-und-querzue-ru/parts/001.md`
- Blob: `ef7a70a9d4feec705f984fcb3ec89f888de2ed55`
- Raw §§1–3 slice SHA-256: `434d87305a91feb3b5fa8b4f30ad4906980db4604393a0ed1a32d8e2bbbfff02`
- Stress-marked script SHA-256: `23450ea30af71561f48a8240c0a2d9c9ef5714a4ea802d27cd5cb1209cf93c3f`
- Current 18-turn map SHA-256: `e743e16ead67bb56f9b38a25c3fb9de8c1224f15db3fa3cf6a6976a432f5d3ae`

## 3. Synthesis lessons

- Keep Algenib as the default narrator and use `gemini-3.8-live`.
- One coherent take uses one guarded `audiobooks` lease, one persistent provider task/WebSocket and a fixed voice/instruction; submit each next whole-paragraph turn only after server `turn_complete`.
- Keep whole paragraphs intact. The current 24 source paragraphs map to 18 turns; do not split sentences to make transport easier.
- A global or local tempo prompt is not a measured result. Compute WPM per turn from the exact submitted text and its own WAV duration.
- The prompt should explicitly prohibit end acceleration, lost endings, paraphrase, repetition of previous turns, and pronunciation drift; still judge only by receipts and audio.
- If guarded admission returns `RESOURCE_CONSUMER_BUSY`, do not bypass the guard, change the consumer, or create an alternate path to the provider. Confirm the previous job's terminal state and no uncertain operation, then make a fresh guarded attempt when the proper consumer is actually available.
- If session state is lost, preserve the raw turn WAVs and trace. Do not silently reconnect and append without marking a new session/take and reviewing timbre continuity.

## 4. Immutable run provenance — critical lesson

An earlier take used a 17-turn chunk map. The map was later revised to 18 turns, but some audit scripts continued to read the shared, now-current 18-turn map while calculating pace for older numbered WAVs. The resulting WPM report did not prove which text had actually been sent for each old WAV.

This is a provenance failure, not a harmless reporting detail:
- Never mutate the shared chunk map in place while any take depends on it.
- At the start of each take, persist an immutable run-scoped snapshot containing the exact full script, ordered chunks, paragraph ranges, per-turn text, word counts, per-turn SHA-256 values, source commit/blob and map SHA.
- Emit a `turn_input_submitted` event before every provider input and include run ID, turn number, paragraph IDs, word count and text SHA. At `turn_saved`, carry the same text SHA plus PCM/WAV bytes, sample count, duration and WAV SHA.
- All pace calculations must join the WAV with this run-scoped text SHA. Never join `turn-07.wav` to whichever chunk map happens to exist today.
- If the binding cannot be recovered, report pace as UNKNOWN. Do not invent a rate and do not use an audit script whose source-map version is not pinned.

For the old partial preview, the 11 preserved WAVs belong to an earlier run/map revision. The independent ASR transcript and MP3 decode/assembly evidence are retained as partial diagnostics, but the newer 18-turn pace calculator is not a valid way to recompute their per-turn WPM. The earlier WPM values in the restore note must remain provisional until the exact original run inputs are independently recovered.

## 5. Post-generation QA: required independent passes

### Container / decode
- Run `ffprobe` on the exact MP3 to be delivered; record codec, rate, channels, duration, bytes and SHA-256.
- Decode the entire file with FFmpeg using fatal-error mode (`-xerror`); require non-empty output and a duration matching the container within 150 ms.

### Independent transcription
- The independent recognizer is Google Live `gemini-3.5-transcribe-live`, not the synthesis model's transcript.
- The input under test is the final delivered MP3. If a full-asset request truncates, mark it failed and transcribe MP3-derived audio segments from the decoded PCM at recorded turn offsets.
- Compare the ordered full text to the pinned source with conservative normalization; report token totals, sequence similarity, insertions/deletions/substitutions, start/end checks, last ten contiguous words and final word.
- Preserve each ASR response and segment receipt. A transcription which ended early is not a pass. A per-turn ASR on original WAVs is a separate generation diagnostic, not final encoded-file verification.

### Audio assembly and signal
- Preserve every raw turn WAV, event trace and output transcript before assembly.
- Assemble only in source order. Target 500 ms intra-section pauses and 900 ms numbered-section boundaries by calculating the deficit after native leading/trailing silence; never blindly append a fixed duration.
- Reconstruct the assembled PCM independently from saved WAVs and gap receipts; require byte identity with the WAV master.
- Inspect exact repeated windows, sample peaks/clipping, RMS, DC offset, leading/trailing silence, pauses and boundary transients. Report measured data, not just PASS.
- No time stretching, playback-rate changes, crossfades, normalization, limiting, denoising, compression, pitch/formant alteration or other post-generation sound changes without explicit owner authorization. Rubber Band is prohibited by default.

### Human listening
Machine checks do not detect everything. A human must review the final MP3 for Algenib timbre stability, double/echo impression, naturalness of pauses, sentence phrasing, endings, and rare names/compounds/Latin. Do not claim human audition unless it actually occurred.

## 6. Failure modes already observed

| Failure | Lesson |
|---|---|
| A one-shot full-section or full-long-text request sounded rushed toward the end | One continuous multi-minute text request does not guarantee steady pace; use whole-paragraph turns in one persistent session. |
| Separate provider sessions per chunk changed timbre | Keep one persistent session for a coherent take; any reconnect is a separately reviewed event. |
| 16 sentence-level turns produced broad pace drift and user-disliked joins | Never split sentence-by-sentence; use complete paragraphs or adjacent paragraph groups. |
| Rubber Band/time-stretch and limiting caused poor joins/doubled impression and were not authorized | Do not use any post-generation tempo/signal processing unless the owner explicitly authorizes a reversible experiment. |
| A full-file Live ASR request stopped mid-§2 | Mark the full request FAIL; transcribe segments extracted from the final decoded MP3 and check the final words. |
| NumPy was unavailable in the host environment | Keep audit routines dependency-light; standard-library PCM16 RMS is sufficient for basic energy scans. |
| An ASR adapter did not pass through the audio file path | Verify the exact submitted MP3/segment path, bytes and SHA before the model call. |
| JSONL trace separators were escaped instead of real newlines | Parse the trace strictly as JSON Lines and verify each row/event. |
| Shared transport telemetry labeled the voice Aoede while the generation config sent Algenib | Treat the explicit `speechConfig`/runner configuration as authoritative; record the telemetry mismatch. |
| Mutable shared chunk map was reused for older WAV pace audit | Freeze an immutable map and text snapshot per run; otherwise pace is UNKNOWN. |

## 7. Current handoff state (2026-12-30)

- Editorial preparation for §§1–3 is complete; 18-turn map and read script are pinned above.
- The earlier partial preview contains only 11 completed turns of an older 17-turn take; it is not a complete §§1–3 recording.
- A later take4 runner was statically preflighted for 18 turns and Algenib, but the guarded provider call failed with `RESOURCE_CONSUMER_BUSY` before generation; no audio was produced in that take.
- The preview's previous per-turn ASR on original WAVs and its signal/assembly checks remain useful diagnostics. They do not prove the final MP3 transcription was complete, because the whole-MP3 request stopped early and the fallback ASR used original WAVs.
- At this checkpoint, **no complete three-section recording exists** and no master is accepted.
- The next run must use the exact 18-turn map and a new unique output directory, create the immutable per-turn source snapshot before synthesis, complete all 18 turns, and then perform the full QA protocol above. No output may be offered as a final/complete file before those gates pass.

## 8. Required handoff package for every pilot / book section

Every handoff must provide:
- exact scope, word count, paragraph count, and expected duration;
- pinned source and read-script hashes;
- run ID, immutable turn-map snapshot hash and per-turn text/audio hash pairs;
- per-turn pace table with provenance, not just a global average;
- full provider event trace and all raw turn WAVs;
- final MP3 metadata, SHA-256, full-decode result;
- independent final-MP3 Google Live transcript and word-diff receipt;
- signal/assembly audit and actual gap measurements;
- explicit PASS / FAIL / UNKNOWN for each gate;
- human-audition status, without claiming review that did not occur.

Do not hand off only an audio URL or only a status sentence.
