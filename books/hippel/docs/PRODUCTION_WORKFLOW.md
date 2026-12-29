# Production workflow — Hippel audiobook

**Canonical branch:** book/hippel  
**Last revised:** 2026-12-29  
**Authority:** this workflow supersedes older experimental notes where they conflict, especially proposals to use sentence-by-sentence chunks or post-generation Rubber Band/time-stretch.

## Production rule

A successful API response is not a finished audiobook segment. A segment is eligible for acceptance only after the source has been editorially frozen, generated in a persistent voice session, assembled without altering tempo, decoded and independently transcribed from the final encoded MP3, and reviewed for acoustic qualities by a human listener. Every step must leave a durable receipt.

The 2026-12-29 two-paragraph pilot is classified as **TECHNICAL_PASS_WITH_PACING_REVIEW**, not an accepted master. Its first paragraph measured 120.77 words/minute, slightly above the 120-WPM review ceiling; the second measured 112.90 WPM. A human acoustic audition for echo/timbre has not been recorded.

## 1. Freeze and edit the text before synthesis

1. Read the exact current text from the canonical translation repository. Record repository, commit, file path, Git blob SHA, and SHA-256 of the stress-marked read script.
2. Keep the lexical text separate from the pronunciation/stress layer. A stress correction must not silently change a word, case, number, punctuation, or syntactic construction.
3. Maintain the book-wide consistency ledger at editorial/CONSISTENCY_LEDGER.md. Add every proper name, recurring term, compound, capitalization decision, stress decision, and unresolved linguistic question. Each entry must carry one of: approved, corrected, open-review, or rejected.
4. Check agreement and government phrase by phrase: gender/number of subjects and predicates; case governed by verbs/prepositions; participle agreement; referents of pronouns; number agreement for families and collective nouns; quote/dash/parenthesis scope.
5. Freeze a read-script revision and checksum before generation. Any subsequent correction creates a new revision and invalidates the previous audio for that text range.

Do not infer a pronunciation correction from ASR alone. Resolve rare words and proper names against the translation, dictionaries, historical context and, where needed, a human Russian editor.

## 2. Chunk and session design

- Default voice: Algenib, until the owner changes it.
- Use one guarded Live lease, one persistent provider task/WebSocket and one fixed voice/system instruction for a coherent passage. Set voice and narrator direction once. Do not reconnect per paragraph or per chunk unless the session is irrecoverably lost; any reconnect makes the take a separately reviewed event.
- Send whole paragraphs or adjacent groups of complete paragraphs at semantic boundaries. Default target is about 30–60 seconds per turn; avoid one-sentence turns and avoid a single multi-minute request.
- Do not split a sentence. Prefer paragraph boundaries; where necessary, group adjacent short paragraphs.
- A text turn may be submitted only after the previous server turn_complete. A turn is incomplete until its own audio and transcript diagnostics have been saved and its completion event recorded.
- The model prompt should explicitly prohibit speeding up near the end, but prompt wording is not itself evidence of compliant pace. Measure every turn.
- Record turn number, paragraph range, exact word count, text hash, audio event count, bytes per event, total PCM bytes, sample count, duration and WAV hash.

The Algenib configuration in the generation request is authoritative. The shared Live transport's current ready/resumed telemetry has been observed to hard-code the label Aoede; do not infer the actual voice from that telemetry field alone. Record the actual speechConfig voice sent by the runner.

## 3. Paragraph pauses and assembly

1. Preserve each native turn WAV independently, immediately on server turn_complete.
2. Assemble native PCM in source order only. Keep the original leading/trailing native silence.
3. Set a default target acoustic paragraph gap of 500 ms. Compute it from previous-turn trailing silence + next-turn leading silence + any inserted silence. Add only the deficit; do not add a blind fixed pause on top of existing silence.
4. Do not overlap turns, duplicate buffers, crossfade, time-stretch, alter playback rate, pitch-shift, normalize, limit, denoise or compress. Rubber Band is prohibited unless the owner explicitly authorizes a particular reversible experiment.
5. Verify the reconstructed PCM from per-turn WAVs plus documented inserted silence is byte-identical to the PCM master. Record sample offsets and exact hashes.
6. Search for exact duplicated audio windows across adjacent turns as a structural diagnostic. This does not rule out acoustic echo within one generated turn.

## 4. Mandatory post-control on the final MP3

Post-control applies to the actual encoded MP3 the user will receive, not merely to the provider's raw-turn transcript or the WAV master.

### A. Container and full decode
- Run ffprobe and record codec, sample rate, channel count, file size and duration.
- Decode the entire MP3 with FFmpeg using error-fatal mode (for example, -xerror) to PCM.
- Require a successful exit, non-empty PCM, and decoded duration matching ffprobe within 150 ms.
- Keep MP3 byte count and SHA-256 in the receipt.

### B. Independent Google Live transcription
- Use the independent Google Live transcription model gemini-3.5-transcribe-live with Russian verbatim input-audio transcription.
- Send the final MP3 audio itself after decoding/resampling into the provider's accepted PCM format. Do not use the generated speech model's own output transcript as a substitute.
- Compare the recognized word sequence with the frozen read script after conservative normalization (case, punctuation and ё/е only). Do not silently normalize lexical substitutions.
- Default automated threshold: sequence similarity at least 0.97, with zero unexplained omissions, repeated clauses, reordering or inserted phrases.
- Explicit end-of-file gate: the final ten expected words must occur contiguously in the recognized tail and the final recognized word must equal the final expected word. This catches many cases where an MP3 ends early even if most of the passage matches.
- Classify each mismatch as likely ASR error, likely pronunciation ambiguity, confirmed spoken deviation, or unresolved. ASR is evidence, not ground truth; rare compounds and surnames require targeted listening when the transcript differs.
- If ASR is unavailable or fails, the MP3 remains unverified. Retry the independent Google Live job after fixing its adapter/runtime fault; do not mark the test as passed.

### C. Pace and continuity
- Preferred delivery range: 100–115 words/minute per logical turn.
- 90–120 WPM is the review band. A turn outside that band is a hold/fail pending a new generation. A turn above 120 WPM must not be waived merely because the following turn is slower.
- Compare pace across turns; target no material upward drift. A difference above 12% triggers review even where the absolute rates are in range.
- Check every paragraph-to-turn mapping, exact order, and event counts. The source paragraph count, generated turn_complete count and saved turn WAV count must agree.

### D. Human acoustic sign-off
Independent ASR, ffprobe and PCM reconstruction cannot determine whether the recording sounds doubled, echoing, phasey, unnatural, poorly joined or tonally inconsistent. A human must listen to the complete assembled MP3 and record:
- voice/timbre consistency from start to finish;
- echo/doubled speech, phase artifacts, clicks, clipping, breaths and noise;
- natural paragraph transition and 500-ms pause;
- first and final syllables, sentence endings and final word;
- names, rare compounds, stress and inflection;
- pace and literary delivery, with timestamped examples.

Never claim that the assistant or a human listener auditioned audio unless it actually happened. If no reliable listening path is available in the execution environment, mark human_audition=not_performed and keep the candidate unaccepted.

## 5. Rework policy

If any technical gate fails, retain the original raw turn files and logs, record the defect and do a new source-generation attempt with a new run ID. If pace fails, adjust the generation-time instruction and/or logical chunk design, then regenerate in a persistent session. If the MP3 end gate fails, inspect the final turn's turn_complete event, PCM byte counts, WAV duration, encoder input, and final decode. Never repair a cutoff by stretching or hiding it with post-processing.

If a proper name or compound is mispronounced, update the editorial ledger with the confirmed pronunciation and rerender the affected logical turn in a fresh consistent session. Do not overwrite or silently replace a previous candidate; keep each take and its disposition.

## 6. Run receipt and reproducibility

Each run receipt must record:
- source repository/commit/blob/path and read-script SHA-256;
- editorial-ledger version and reviewed paragraph range;
- model, actual configured voice, prompt revision, connection/session identifiers and reconnect events;
- per-turn text range/word count/text hash/audio hashes/event counts/duration/WPM;
- native silence and inserted pause calculations;
- master WAV/FLAC/MP3 byte counts, hashes and durations;
- PCM assembly equality and duplicate-window audit;
- final MP3 ffprobe/full-decode result;
- independent Google Live ASR model, transcript, token counts, similarity, final-ten-word result and every difference;
- human listening status, timestamped notes and reviewer sign-off;
- explicit disposition: accepted, rework-required, or experimental-not-accepted.

Keep raw PCM/WAV and event logs for every take. A later mastered copy must remain separate, reversible and explicitly authorized.

## 7. Lessons from 2026-12-29

- A prior six-block take ended at 142.37 WPM after starting at 99.12 WPM. Prompt-only pace direction did not prevent end acceleration. It was not accepted.
- Sentence-level segmentation created too many cuts and joins and was rejected by the owner. Use paragraph-sized semantic chunks in one persistent session.
- A prior Rubber Band candidate was rejected by the owner and had not been authorized. No post-generation tempo changes are permitted going forward.
- The first two-paragraph runner failed after generation because it imported numpy in a host environment without numpy. The silence detector was rewritten with the Python standard library. Test assembly dependencies before calling Live.
- The first independent ASR adapter failed after recognition because its audio-item record omitted the source path. The path is now carried explicitly. Validate the ASR adapter before the paid/provider run.
- The first event-trace writer used escaped backslash-n text instead of real JSONL line separators. The runner was corrected to write one JSON object per physical line. Validate that the trace parses as strict JSONL.
- Kaggle publishing through an ordinary host subprocess lacked the correct credentials. Use the profile-routed DevCoveer Kaggle CLI for the intended project/account, then require status=ready and authenticated file-list read-back. The first large one-turn package hit disk quota when uploading WAV/FLAC; a compact MP3+QA package was successfully published and read back.
- Two separately submitted paragraph turns produced uneven pacing: 120.77/112.90 WPM in the first take, then 91.41/113.09 WPM (+23.72% drift) in the slower second take. A single text turn containing both short adjacent paragraphs produced 113.44 WPM and eliminated the separately stitched join.
- The one-turn passage retained a measurable native low-energy paragraph pause of about 700 ms (35.59–36.29 seconds at an RMS threshold of -48 dBFS). The pause is measured silence, not a human judgement of naturalness; no silence was inserted in post.
- One-turn output MP3 passed full FFmpeg decode and independent Google Live transcription (121/121 words; 0.9917 similarity; final ten words and final word «порядку» present). The only lexical ASR mismatch was the rare compound «придревнейших» versus «предревнейших»; keep the source form and request human pronunciation confirmation.

## Current pilot disposition

See runs/2026-12-29-two-paragraph-one-turn-native-live-qa.json and editorial/CONSISTENCY_LEDGER.md. The preferred candidate generates both paragraphs as one text turn and measures 113.44 WPM with a native ~700-ms paragraph pause. The MP3 passed full decode and independent Google Live transcription, including the final-ten-words gate. It remains unaccepted as a final master until a human listener signs off on echo/doubling, Algenib timbre, pause naturalness and the compound «древнейших-придревнейших». Earlier split-turn takes remain archived as rejected pacing experiments.
