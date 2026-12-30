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


## Addendum — run-scoped provenance and final-MP3 ASR (2026-12-30)

This addendum is mandatory for every new take. It closes two observed audit weaknesses: a mutable chunk map was later reused to calculate pace for WAVs generated against an earlier 17-turn map, and the partial-preview ASR was run on original provider WAVs after a whole-MP3 request truncated. Those checks must not be conflated.

### Immutable input snapshot before synthesis

1. Before opening the Live session, write a run-scoped input snapshot inside that run's unique output directory. It must include the exact full read script, the exact ordered chunk list, paragraph/section IDs, text for each turn, whitespace word count, each turn's SHA-256, full script SHA-256, source commit/blob, and chunk-map SHA-256.
2. The snapshot is immutable for the life of that run. Never overwrite or replace a shared `sections-*-chunk-map.json` in place while older audio runs still exist. A changed chunk map creates a new revision and a new take directory.
3. At each text dispatch, emit a `turn_input_submitted` trace row containing run ID, turn number, paragraph range, exact word count, text SHA-256 and input sequence number. At `turn_saved`, repeat that same text SHA-256 and include PCM bytes, WAV bytes, duration, sample rate, packet count and WAV SHA-256. A WAV with no matching submitted-input receipt is unbound and cannot be used for pace scoring or assembly.
4. Calculate each turn's WPM only from the word count in that turn's run-scoped input snapshot and the duration in its corresponding WAV. Never calculate pace by joining numbered WAV filenames to a newer/current chunk map. If source-text-to-audio provenance cannot be proved, set pace to UNKNOWN rather than publishing an inferred number.
5. Preflight must validate the exact snapshot and all 18 logical turns for the current §§1–3 pilot (1,350 words, 24 source paragraphs). Write the snapshot and preflight receipt before any provider call. Use a unique output directory and task/run UUID for every take.

### Pace and localized repair

- Measure every turn independently; do not let an acceptable average hide a fast or slow turn.
- Preferred pace remains 100–115 WPM; 90–120 WPM is the outer review band. A turn outside that band is a source rerecord, not a post-production speed adjustment.
- Adjacent-turn drift over 12% triggers review. Check long sentences, closing clauses, and short paragraphs separately.
- A localized pace instruction (for example 95–100 WPM) is not evidence that the generated result met that rate. The saved WAV must be measured against its exact frozen turn text.
- Preserve all failed takes and their receipts as diagnostics; never silently replace the source, average away outliers, or combine unbound WAVs from different maps.

### Independent transcription must cover the delivered MP3

1. The authoritative independent transcription target is the exact final encoded MP3 that will be handed to the listener—not the provider's own synthesis transcript and not the original provider WAVs.
2. Decode that MP3 to PCM and attempt one independent Google Live transcription request. If the transcription terminates before the end or is otherwise incomplete, mark that request FAIL; never treat its partial text as a successful sample.
3. When a whole-file request exceeds the model's practical input limit, split the **decoded final-MP3 PCM** at the recorded turn sample offsets (preserving exact order and boundaries) and send each MP3-derived segment to the independent Google Live transcription model in separate admitted sessions. Record the source MP3 SHA, segment offsets, segment SHA, model, task/run ID and complete returned transcript for every segment. This is still a transcription of the delivered MP3; retranscribing the original WAVs is only a separate provider-output diagnostic.
4. Concatenate the segment transcripts in order and compare against the frozen full script. Use conservative normalization only (case, punctuation, and ё/е); retain lexical substitutions as explicit review findings. Check no missing, inserted, reordered or duplicated spans; verify every segment's start and end, the final ten words contiguously, and the exact final word.
5. Save all raw ASR responses and the sequence-alignment report. An incomplete segment, uncertain task outcome, missing final word or unexplained deletion is a hard FAIL and blocks handoff.

### Do not overstate what machine checks prove

- ffprobe plus full `ffmpeg -xerror` decode proves container/decode integrity, not textual completeness.
- Reconstructed-PCM byte identity proves deterministic assembly of the preserved parts, not correct pronunciation.
- ASR word coverage detects likely omissions and lexical deviations, but does not prove that there is no echo/doubling, that pauses sound natural, or that Algenib timbre remains perceptually stable.
- RMS/peak/clipping, DC offset, silence and boundary-transient checks are signal diagnostics, not human acoustic sign-off.
- Human audition remains mandatory for echo/doubling, timbre continuity, natural pause quality, names, rare compounds and Latin pronunciation.

For the consolidated decision log and failure-prevention lessons, see [PRODUCTION_LESSONS_2026-12-30.md](PRODUCTION_LESSONS_2026-12-30.md).


## Take5 findings and provider choice for the full book (2026-12-30)

The complete §§1–3 Live take proved that a persistent Live session is not, by itself, a pace-control mechanism. Its 18 measured paragraph-group turns had a median of 120.59 WPM, nine turns above the 120-WPM outer limit, a maximum of 154.85 WPM, and a +35.13% first-to-last increase. A per-turn style instruction asking for 95–100 WPM did not reliably constrain the measured output. Do not start the full book with this Live pacing strategy.

Google's current documentation distinguishes the two use cases: Gemini Live is for interactive, real-time conversation, while Gemini 3.8 Flash TTS is tailored to exact text recitation, narration and audiobooks. Algenib is listed as a prebuilt voice. TTS delivery instructions belong in `speech_metadata.style`, separate from the verbatim text. References:
- https://docs.cloud.google.com/gemini/platform/models/text-to-speech
- https://docs.cloud.google.com/gemini/platform/models/gemini/3-8-flash-tts
- https://firebase.google.com/docs/ai-logic/models

### Guarded TTS model registration gate

A first Algenib A/B probe was prepared for the fastest Take5 source passage (107 words, §3 paragraph 10), with two pace styles. It was submitted through the normal `audiobooks` resource guard using `gemini-3.8-flash-tts`. The control plane rejected admission with `RESOURCE_UNKNOWN_MODEL` before any provider request or audio generation. No TTS audio exists from that probe.

Before another TTS attempt, the exact model `gemini-3.8-flash-tts` must be registered and authorized in the central resource-control model policy for the audiobook consumer, with its provider/model/cost policy recorded. Do not send the same request through an unguarded SDK, alternate key, direct REST call, or another consumer to evade the denial. Once the registry authorizes it, rerun the A/B on the same frozen 107-word passage, measure actual WPM, independently transcribe the generated WAV, and review pronunciation and timbre. Only then choose a TTS production configuration.

For any TTS take, preserve the same immutability and QA gates above. Do not infer that a natural-language rate request succeeded: measured per-turn WPM remains authoritative. Check for stable Algenib timbre across separate whole-paragraph requests before using them at book scale. Respect the model's output/token limits by grouping complete source paragraphs into bounded requests; never split sentences merely to satisfy transport limits.


## 8. Listener-directed delivery and source-scope closure (2026-12-30)

- The owner reports Take5's voice and perceived tempo are comfortable. Preserve that overall tempo; improve phrasing by varying pauses at semantic/syntactic boundaries, adding sparse semantic emphasis and only restrained dry irony where the author supports it. Do not make the entire reading slower or theatrical.
- Pronunciation watch: articulate both components of «вкривь-вкось», especially the final soft consonant in «вкось». In «мельничными, жерновыми и почечными камнями», «жерновыми» is an adjective modifying «камнями»; do not change it to «жернова́ми».
- A final MP3 may legitimately end with an ellipsis only when the frozen source scope itself ends there and a continuation has been explicitly declared. A last-N-words check is not a completeness check. Before acceptance, compare the final delivered words against the full intended canonical source range, including adjacent files and paragraph continuations. Verify that the final sentence and paragraph end are complete, or document the intentional open boundary and link its next source fragment.
- On `RESOURCE_CONSUMER_BUSY`, do not bypass the guard, switch consumer, or try an unguarded provider path. Establish that the prior job is terminal and that the actual guarded consumer is free before retrying.


## Take6d outcome — source-complete §4 continuation (2026-12-30)

A successful Take6d run appended the two frozen §4 paragraphs after the Take5 §§1–3 diagnostic. It used one guarded `audiobooks` lease, one persistent Live session and three sequential inputs (54 / 44 / 54 words). The combined master now ends at the complete source sentence «…всё без исключения делало его человеком необыкновеннейшим для своего времени.»

Technical checks: FFprobe and full fatal-error FFmpeg decode passed. Final master SHA-256 `60392569383d80d8001ffb3227e4c0b06e65f8d95ce0d2b380d9981c1c676e4c`; duration 760.330083 seconds. Take6d per-turn WPM: 93.10 / 144.90 / 107.64. Turn 2 is HOLD, so Take6d is diagnostic-only, not an accepted master. Independent ASR of the final MP3 and human listening remain outstanding. Prior same-day restore notes saying no Take6 audio existed are superseded by the Take6d record in `PRODUCTION_LESSONS_2026-12-30.md`.


## Take6e preferred diagnostic candidate — 2026-12-30

Take6e is now the preferred listening candidate for the §4 continuation, replacing Take6d's three-turn grouping. Use two sequential whole-sentence groups (54 / 98 words) in one persistent guarded Live session. Measured rates were 113.25 and 121.31 WPM; the 98-word group is 1.31 WPM over the 120-WPM outer boundary. The combined master decode passes and its final source sentence is complete, but Take6e remains diagnostic-only: independent final-MP3 ASR is partial and human listening remains pending. See `PRODUCTION_LESSONS_2026-12-30.md` for exact checksums, ASR segment results and Kaggle links. Do not attempt post-generation speed correction.

## Host-runner execution archive (2026-12-30)

The actual Take5/Take6e production execution path was recovered from the DevCoveer RKB host workspace and is now archived in this repository. For exact account routing, the Vault-backed authority bundle sequence, pinned runtime versions, commands, receipts and the Take7 boundary, use [the execution runbook](../ops/EXECUTION_RUNBOOK_2026-12-30.md). Exact Take5 and Take6e runner source, the authority-bundle helper, Take5 preflight, and the prepared Take7 inputs are stored under [ops/](../ops/README.md).

Important: the Take5 runner is fixed to 18 turns / 1,350 words and the Take6e runner is continuation-only. Neither is a Take7 runner. Take7 audio has not been generated.
