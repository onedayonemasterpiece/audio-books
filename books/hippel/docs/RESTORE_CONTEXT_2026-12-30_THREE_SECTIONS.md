# Restore context — Hippel §§1–3, 2026-12-30

## Current outcome

**Editorial preparation: complete. Take5 generated all 18 turns and complete §§1–3; technical assembly and final-MP3 structural coverage checks passed, but pace failed and the take is diagnostic-only, not an accepted master.**

The requested pilot is three consecutive numbered sections, not three short prose paragraphs and not the earlier one-minute repeat sample:

1. §1 «Имя» — 83 words, 1 paragraph.
2. §2 «Семья» — 422 words, 8 paragraphs.
3. §3 «Родословное древо» — 845 words, 15 paragraphs.

Total: **1,350 words, 24 paragraphs**, roughly 13.5–15 minutes at 90–100 WPM or 12–13 minutes at 105–112 WPM. §4 «Легенда» and translator's notes are excluded.

## Pinned source and editorial artifacts

- Source repository: `onedayonemasterpiece/idea-hub`
- Commit: `dfd7a398b7518034274cb3a370b4afd9bf9a2c4f`
- Path: `work/hippel-kreuz-und-querzue-ru/parts/001.md`
- Blob: `ef7a70a9d4feec705f984fcb3ec89f888de2ed55`
- Raw §§1–3 slice SHA-256: `434d87305a91feb3b5fa8b4f30ad4906980db4604393a0ed1a32d8e2bbbfff02`
- Stress-marked read script SHA-256: `23450ea30af71561f48a8240c0a2d9c9ef5714a4ea802d27cd5cb1209cf93c3f`
- 18-turn chunk map SHA-256: `e743e16ead67bb56f9b38a25c3fb9de8c1224f15db3fa3cf6a6976a432f5d3ae`

The prepared text was checked against the pinned source after removing only acute stress marks and Markdown emphasis. **Lexical fidelity passed**: no words, sentences, order, inflections or punctuation were intentionally rewritten. All 24 source paragraphs are represented exactly once, in order, by 18 whole-paragraph turns (31–107 words). No sentence or paragraph is split.

The detailed expanded consistency ledger is `books/hippel/editorial/CONSISTENCY_LEDGER.md`, version 1.1. It records morphology/agreement, terminology, stress cues and unresolved pronunciation questions. Several rare names/Latin and historical terms remain provisional and require actual listening; they are not silently normalized.

## Audio run attempts

All attempts used Algenib, `gemini-3.8-live`, one guarded Live session per take, and separate output folders. Failed takes are diagnostic only and must never be merged into a master.

| Take | Job ID | Completed WAV turns | Findings | Outcome |
|---|---|---:|---|---|
| 1 | `job_b78f242cf0b2e32cb634695a` | 11 / 17 | 857 words, 7:54.8 after pause assembly. §2 para 8: 144.88 WPM; §3 paras 4–5: 121.90 WPM. Other completed turns ranged 90.05–112.91 WPM. | Cancelled; incomplete; diagnostic preview salvaged |
| 2 | `job_5fb8013d1129f688b8674c09` | 6 / 17 | §2 para 3: 120.61 WPM; §2 paras 4–5: 127.77 WPM. | Cancelled; reject |
| 3 | `job_178f72de7540c39f14fd0e0c` | 1 / 18 | §1 para 1: 79.30 WPM after an overly slow global instruction. | Cancelled; reject |
| 4 | `job_cf9668e7b8147471ff5d9d36` | 0 / 18 | Guarded provider trace: `RESOURCE_CONSUMER_BUSY` before ready/text/audio. Preflight recorded `provider_call_made=false`; no WAV exists. | Failed before synthesis |

The take-1 WAV directory contained an additional `turn-11.wav` written before cancellation; a fresh inventory and strict JSONL trace confirmed 11 `turn_complete` and 11 `turn_saved` events. It covers all of §§1–2 and §3 paragraphs 1–6. The assembled partial preview is deliberately separate from a master:

- Private Kaggle dataset (status read back as `ready`): https://www.kaggle.com/datasets/zigomaro/hippel-3-section-partial-audition-20261230-v2
- MP3: `hippel-sections-01-03-partial-11-turns-preview.mp3`
- Duration: 474.84 s (7:54.8); 857 words; 11 whole-paragraph turns.
- MP3 SHA-256: `ef92017bf03b77cfacf1b7f126b722260f5759ee021c9b6463da62635e942c71`; bytes: 7,599,020.
- WAV SHA-256: `390db74a2e73ee17124e4c59e4c5ca64bfed25304ae7dd563a4f83d1e331b015`.
- Full MP3 fatal-error decode passed. Independent ASR and human listening have not been performed. The two hard pace failures remain explicit in `evidence/manifest.json`.

Coverage: §1 complete; §2 complete (including the earlier two paragraphs); §3 paragraphs 1–6 complete. The last nine paragraphs of §3 (493 words) are not in this preview. This is offered only for audition of voice/timbre and new prose, not as the requested complete three-section recording.

Take 4 runner SHA-256: `274348480ebd41b83e7c29f04bc649e3abc5da2eda2b23d25f4e5afb5821f1c2`. Its static preflight passed with 1,350 words, 24 paragraphs, 18 turns, Algenib fixed, 105–112 WPM global instruction and 95–100 WPM local cues for previously fast passages. Output directory: `.devcoveer/runtime-tmp/hippel-secure-zigomaro-20261227/sections-01-03-three-sections-take4-20261230/Algenib/`. It contains only the preflight JSON and a two-event error trace, not audio.

The prior jobs are terminal (cancelled/failed), and the registered host process tree showed no orphan synthesis process. Host service inventory does not expose a separate resource/admission service or a read-only lease-state endpoint. Do not retry repeatedly or bypass `run_guarded` / central admission. Resume only after the canonical audiobook consumer can obtain a fresh guarded lease.

## Required next run

- Use the exact source SHA and current 18-turn map above.
- Keep one persistent `gemini-3.8-live` session, Algenib, and one guarded lease for all 18 turns.
- Keep whole paragraphs intact; use the current 18-turn map.
- Use the current take-4 pacing approach as the next candidate: 105–112 WPM baseline, 95–100 WPM cues only for §2 paras 3, 4, 5, 8 and §3 paras 4–5. Validate every turn from its native WAV duration; hard review outside 90–120 WPM, with 100–115 WPM preferred.
- Preserve raw WAVs, PCM packet counts, strict JSONL provider trace, per-turn word counts/durations/WPM, hashes and gap measurements.
- Do not use time stretching, tempo change, normalization, limiting, compression, denoising, pitch/formant alteration or crossfades.
- After all turns complete, verify the assembled full MP3 with ffprobe and full fatal-error FFmpeg decode; run independent Google Live ASR against the final MP3 and check word sequence, last ten words and final word.
- Do not call ASR evidence proof of no echo or human acoustic quality. Human listening is still required for timbre stability, double/echo impression, pause naturalness, compound «древнейших-придревнейших», names and Latin.
- Do not publish a final Kaggle dataset or mark the audio master accepted until the **complete** three-section recording passes technical checks and is human-auditioned.

## What must not be repeated

- Do not offer the previous 121-word / 64-second two-paragraph §2 sample as if it meets this request.
- Do not replace §§1–3 with only a short part of §2.
- Do not average away per-turn tempo failures.
- Do not stop a take at the first imperfect WPM reading if the guarded session is healthy; finish and preserve the full diagnostic take, then decide on localized rerecording. Only stop early for a safety/resource error, dropped/uncertain text input, or another concrete fatal condition.
- Do not claim a completed three-section audio file exists. At this checkpoint, it does not.


## Independent post-generation QA — preview MP3 (completed 2026-12-30)

The earlier claim that this preview had not yet been checked by independent ASR is superseded by this section. The checks below were actually run after the MP3 was generated and published.

### 1. Independent Google Live transcription

Model: `gemini-3.5-transcribe-live`, admitted via `ai_resource_control.run_guarded`, consumer `audiobooks`.

A first single-request transcription of the 7:54.8 MP3 stopped at 343/848 normalized tokens, ending in the middle of §2 paragraph 5 («…годками им помогал»). This was a real incomplete ASR result and was marked FAIL; it is retained in the working diagnostics, not used as the passing completeness check.

The follow-up used **11 separate Live ASR sessions, one on each original WAV**, in the exact generation order. Each WAV input SHA-256 was compared with the corresponding `turn_saved` receipt. All 11 ASR jobs completed and each transcript was persisted independently before the next job.

Combined word diff, recalculated from the pinned source and the 11 returned transcripts:
- Expected: **848 normalized tokens** (857 whitespace-split source words).
- ASR: **840 normalized tokens**.
- Sequence similarity: **0.9727**.
- Aligned diff: **0 deleted tokens, 0 inserted tokens, 17 substitution groups**.
- The eight-token count delta comes from the model fusing initialisms such as `А.Б.В.` and `Э.Ю.Я.` into single ASR tokens, not from eight missing words.
- The final ten normalized words match contiguously and exactly: «старейшиной по возрасту в обиходе их попросту звали ящичными господами». Final source word and ASR word both: «господами».
- Every one of the 11 segment endings is present; the ASR word-diff report shows no deleted or inserted token spans in any of the 11 segments.

Important ASR substitutions (do not auto-edit the canonical source from ASR alone):
- «древнейших-придревнейших» → ASR «древнейших-предревнейших»;
- family-name forms: «Розентали» → «розентальцы» in one place; «Розенталей» → «розенталии» in another;
- Latin `Seniori Familiae` was rendered phonetically in Cyrillic («синьори Фамильяйя» / «сеньоры фамиля»); audio pronunciation needs human review;
- «Сет» → ASR «Сэт»;
- «Ноева»/«Ноевого» and the three measurements «триста / пятьдесят / тридцать» have ASR inflection/number formatting variants (the last are output as 300 / 50 / 30);
- a small number of case/ending mismatches around «таинство/таинству» and «Божия/Божьего»;
- the letter-name initialisms are segmented differently by ASR.
These are substitution/pronunciation issues, not automatically omissions. Human listening is required to decide whether any reflect actual spoken errors.

### 2. Audio/signal and assembly audit

A separate audit reconstructed the complete preview PCM from the 11 preserved original turn WAVs, in order, applying exactly the measured native silence plus the calculated deficit to 500 ms intra-section / 900 ms inter-section gaps.

Results:
- reconstructed PCM is **byte-identical** to the published WAV (22,792,324 PCM bytes);
- all 11 turns appear exactly once and in source order;
- provider trace has 11 `generation_complete`, 11 `turn_complete`, and 11 `turn_saved` events; all saved WAV SHA values match their event receipts;
- MP3 ffprobe: mono MP3, 24 kHz, 128 kbit/s, 474.841958 seconds;
- full fatal-error FFmpeg decode (`-xerror`) passed;
- decoded MP3 duration matches WAV; codec decoder padding was 45 samples (1.875 ms), within the allowed codec tail padding;
- sample peak in source WAV: −1.301 dBFS; RMS: −17.759 dBFS; DC offset: −73.07 dBFS;
- no clipped/near-full-scale samples, in the entire WAV or in any of the 11 individual turns;
- exact repeated 1-second PCM windows at a 0.5-second stride: **0**;
- beginning/end are present as non-zero audio; measured leading silence 30 ms, trailing silence 340 ms;
- measured inter-turn gaps meet targets: 500 ms within sections, 900 ms between numbered sections.
No time stretching, tempo change, normalization, limiting, compression, denoising, pitch/formant alteration or crossfade was used.

### 3. Remaining non-accepted items

The ASR and mechanical signal/assembly checks above do **not** make this preview a master. It remains a diagnostic partial take:
- two hard per-turn pace failures remain: turn 7 (§2 p8) 144.88 WPM; turn 10 (§3 pp4–5) 121.90 WPM;
- §3 last nine paragraphs (493 words) are not recorded;
- human listening has not been performed. Echo/doubling, voice timbre consistency, naturalness of pauses, and rare names/Latin pronunciation remain UNVERIFIED.

### 4. Evidence files and verified publication

Private Kaggle dataset, updated with post-generation evidence and read back as `ready`:
https://www.kaggle.com/datasets/zigomaro/hippel-3-section-partial-audition-20261230-v2

The read-back lists the MP3, full independent ASR JSON/text, 11 per-turn ASR JSON receipts, word-diff report, signal/assembly audit, QA summary, manifest and provider trace.

Canonical local evidence paths (under the RKB scratch root):
- `sections-01-03-diagnostic-preview-20261230/independent-asr-by-turn-v6/independent-transcription.json`
- `sections-01-03-diagnostic-preview-20261230/independent-asr-by-turn-v6/independent-transcription.txt`
- `sections-01-03-diagnostic-preview-20261230/independent-asr-word-diff-report.json`
- `sections-01-03-diagnostic-preview-20261230/signal-and-assembly-audit.json`
- `sections-01-03-diagnostic-preview-20261230/boundary-transient-audit.json`
- `sections-01-03-diagnostic-preview-20261230/manifest.json`

The word-diff report is the machine-verifiable completeness receipt for this **partial preview only**. Do not extrapolate it to the missing nine paragraphs of §3 or claim a full three-section narration exists.


### Boundary transient addendum (2026-12-30)

A second sample-level audit checked the ten joins independently of the assembly reconstruction:
- every join measures exactly 500 ms intra-section or 900 ms at the two section boundaries;
- the last source sample before each gap is zero; the first sample after the gap is 0–28 in absolute PCM16 units;
- there are 37 low-energy runs longer than 250 ms below −48 dBFS across the 7:54 sample; two are 870/900 ms and 900 ms below −60 dBFS, at the two numbered-section transitions;
- no clipping, repeated 1-second blocks, or missing/duplicated/reordered turn material was detected.

This is a numerical transient/pause check, not a perceptual click or echo test. Naturalness of the short pauses and any double/echo impression remain unverified until a human audition.


## Provenance correction and execution checkpoint (2026-12-30, later review)

A post-review found that the old partial WAVs were generated with an earlier 17-turn map, while the shared `sections-01-03-chunk-map.json` was subsequently replaced by an 18-turn revision. The scripts `audit_live_progress_sections_01_03.py`, `audit_live_progress_sections_01_03_take2.py` and `audit_live_progress_sections_01_03_take3.py` read the current 18-turn map while calculating WPM for those older WAVs. Their resulting per-turn WPM tables are therefore **not admissible** for those old runs. Do not use them. The 17-turn run's previously recorded WPM figures in the table above remain provisional until the original exact per-turn input map/text can be recovered and re-bound to the WAVs. For any unbound turn, pace is UNKNOWN.

The older partial preview's whole-file MP3 ASR request did stop at 343/848 tokens. The follow-up independent ASR used the original provider WAVs, not segments extracted from the final MP3. That follow-up is still a useful generation-output/text diagnostic; it must not be described as a completed independent transcription of the delivered encoded MP3. The preview's ffprobe, full-decode, assembly byte-identity and signal checks remain valid for the specific partial artifact they measured.

The later 18-turn take4 runner was statically preflighted, but the guarded provider call failed before generation with `RESOURCE_CONSUMER_BUSY`. Its isolated output directory contains preflight evidence and a short error trace, but no generated WAV. No consumer switch or unguarded provider fallback was attempted.

A subsequent local DevCoveer tool request returned a tunnel-client polling failure; no audio side effect was attempted through another route. This is an environment access blocker, not evidence that admission has become available.

**Current disposition:** the partial preview remains diagnostic-only; exact per-turn pacing of its old WAVs is UNKNOWN pending immutable input provenance; final-MP3 independent ASR is incomplete; the complete 18-turn §§1–3 take has not been generated. Resume only through the normal guarded audiobook consumer after DevCoveer access and admission recover, using a fresh unique run directory and an immutable 18-turn input snapshot.


## Latest execution checkpoint — Take5 completed (2026-12-30)

Take5 supersedes the earlier "audio generation blocked" status at the top of this restore note. The earlier attempts and partial preview below remain historical diagnostics.

- Run/task ID: `52a0a2db-cc45-4227-b215-8b6efec8fd6f`; runner SHA-256: `1fb1c049edd2069bcda685c9587b6d41a05457b5316c996bc9b6462adb5914b4`.
- Model: `gemini-3.8-live`; voice Algenib; guarded `audiobooks` consumer; one persistent session, no reconnect.
- Exact immutable run-input snapshot SHA-256: `83cb4137b52347f827b525e775405a46cbd413f682f4393b85e9910eff81445c`.
- All 18 turns submitted and saved, all 18 input/WAV receipts reconciled against matching text SHA and the snapshot hash.
- Output: `algenib-sections-01-03-three-sections.mp3`; 13,517,324 bytes; 675.790 seconds; SHA-256 `645830adfaf5efb4284409f81fb61a5c7471951d4fd2ea32a173dbe544cb9d4f`.
- Full MP3 decode passed; decoded frame count matches WAV; independent WAV reconstruction from the 18 turn WAVs and gap receipts is byte-identical. Peak −0.389 dBFS; RMS −16.261 dBFS; zero clipped samples; DC −75.822 dBFS; zero repeated exact 1-second windows.
- 18/18 segments were independently transcribed from the decoded final MP3 with Google Live `gemini-3.5-transcribe-live`. Canonical alignment: 1,325 expected / 1,327 actual tokens, 0.97662 similarity, 1,295 equal, 33 replacements, 0 pure deletes, 0 pure inserts. Last ten words contiguous and exact; final word «одной». Structural coverage is supported; lexical review remains open. ASR segment transcripts stabilized after 8 s quiet; no server `turn_complete` event was emitted for these inputs.
- Pace failed: median 120.59 WPM; min 90.88; max 154.85; first-to-last drift +35.13%. Nine of 18 turns exceed the outer 90–120 WPM band (turns 5, 6, 8, 11, 13, 15, 16, 17, 18); three are in review band (1, 9, 12); only six are preferred. See `PRODUCTION_LESSONS_2026-12-30.md` for the full turn-by-turn table.
- No human listening performed; timbre continuity, echo/doubling, natural pause quality and pronunciation remain unverified.
- **Disposition: complete diagnostic recording only, NOT MASTER.** Do not time-stretch or otherwise alter the generated pace.

### Independent TTS strategy probe

A two-style A/B probe was prepared for the worst Take5 source passage (§3 p10, 107 words) using `gemini-3.8-flash-tts` / Algenib. The same normal `audiobooks` guard denied admission with `RESOURCE_UNKNOWN_MODEL` before a provider request. No TTS audio was generated. The exact model needs authorized central resource-control policy registration before another attempt. Do not use an unguarded alternate path.

### Private QA package

Dataset status was read back as `ready`, and the remote file list confirms the MP3 plus QA evidence:
https://www.kaggle.com/datasets/zigomaro/hippel-three-sections-algenib-take5-20261230

### Next steps

1. Obtain the authorized registration of `gemini-3.8-flash-tts` in the central resource-control model policy for the audiobook consumer.
2. Re-run the same 107-word A/B sample with Algenib using TTS `speech_metadata.style` pace direction. Measure WPM, verify exact text with independent ASR, and compare timbre / pronunciation. A prompt request is not a measured pace result.
3. Only after a successful TTS pilot, create a fresh immutable full §§1–3 TTS run and repeat all existing post-generation gates. Do not move to full-book production from Take5.
4. Keep Take5 as a complete diagnostic reference; never merge it into a later master.


## Latest continuation checkpoint — §4, 2026-12-30

§3's final paragraph in part 001 ends with an intentional ellipsis: «…выясняется из одной…». Its exact continuation is the next source paragraph in part 001: «…легенды, которую в семействе хранили по преданию — а значит, не в Ноевом ковчеге с его пятью особыми замками. Из любопытства я расскажу её так, как получил». The next paragraph in part 002 is the first portrait of Adam Sem Ham Japheth and ends «…делало его человеком необыкновеннейшим для своего времени.» These are the two paragraphs requested on 2026-12-30; together they comprise 152 words and are prepared in three complete logical turns (54 / 44 / 54 words), lexical content unchanged, stress marks only.

Listener directions: Take5 was judged by the owner as generally good and at a comfortable pace. Improve articulation of «вкось» in «вкривь-вкось»; retain adjective «жерновыми» in «мельничными, жерновыми и почечными камнями»; vary pauses by logic, use selective semantic accents and light dry irony only where the text supports it. Do not reduce the overall pace across the board.

Take6 generation is **NOT COMPLETE**. The first runner version failed before provider start (`KeyError: run_guarded`); the second session was cancelled because no initial text had been queued; the corrected third attempt passed guarded preflight but received `RESOURCE_CONSUMER_BUSY` before any provider audio. No Take6 WAV/MP3 is an accepted output. Do not reuse or merge those failed attempt directories. Resume only after the actual guarded `audiobooks` consumer is verifiably available; preserve the single-session/three-turn rule and run independent ASR on the final appended MP3, with the final complete source sentence checked explicitly.

Scope-QA correction: Take5's ASR check of the final ten words was valid only for the 1,350-word §§1–3 sample. It did not prove complete source coverage because that sample intentionally stopped at an open sentence. Future QA must confirm the complete intended source boundary, not just the end of a frozen partial script.


## Superseding generation checkpoint — Take6d, 2026-12-30

**This addendum supersedes the earlier same-day statements that no §4 audio had been generated.** Those statements were accurate before the successful fourth attempt; they are no longer the current status.

- Successful Take6d run: `3cec5d1b-198f-482d-8ad9-09b09d2715e7`; DevCoveer job `job_0e9b60b75c71e0bfbf1ee3b2` completed with exit code 0.
- Scope: two consecutive §4 paragraphs, 152 words, three sequential inputs of 54 / 44 / 54 words in one guarded `audiobooks` lease and one persistent `gemini-3.8-live` / Algenib session; no reconnects. Exact per-turn source/read-text hashes are bound to three saved WAV receipts.
- Combined master §§1–4 MP3 SHA-256: `60392569383d80d8001ffb3227e4c0b06e65f8d95ce0d2b380d9981c1c676e4c`; 15,208,364 bytes; 760.330083 seconds. Full FFmpeg fatal-error decode and ffprobe passed.
- Take6d frozen run snapshot SHA-256: `7323b3b99d260c49f1a68cf81cd50995281d0308cf4c6a29c4e0da45b5b44353`; stress-marked read script SHA-256 remains `cc30d4d7e2945dfb02d8dd7245dfdbdc8607ea1cfab586960d7f1fb111721372`.
- Per-turn pace: turn 1 93.10 WPM (REVIEW); turn 2 144.90 WPM (HOLD); turn 3 107.64 WPM (PREFERRED). Turn 2 is outside the 90–120 WPM hard review band. Do not mask this with aggregate pace or post-generation speed changes.
- Source boundary now completes: the full final sentence is «…всё без исключения делало его человеком необыкновеннейшим для своего времени.» The same-session provider diagnostic transcript contains it. This fixes the earlier incomplete Take5 scope, but it does not replace independent ASR.
- Independent ASR of the delivered final MP3 remains **NOT VERIFIED**. `gemini-3.5-transcribe-live` returned WebSocket HTTP 404; `gemini-3.8-live` transcription attempts did not produce an input transcript. Human audition also remains **NOT PERFORMED**. Therefore this is a diagnostic candidate, not an accepted master.
- Private Kaggle package (CLI readback verified all files): [https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6-20261230](https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6-20261230). Full master: [https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6-20261230?select=hippel-sections-01-04-opening-algenib-take6.mp3](https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6-20261230?select=hippel-sections-01-04-opening-algenib-take6.mp3). §4 continuation only: [https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6-20261230?select=hippel-section04-continuation-take6.mp3](https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6-20261230?select=hippel-section04-continuation-take6.mp3). Access requires the signed-in Kaggle account to have permission.


## Current preferred candidate — Take6e, 2026-12-30

Take6e is the preferred diagnostic listening candidate for the continuation because two whole-sentence turns (54 / 98 words) are more even than Take6d's 54 / 44 / 54 split and Take6f's 54 / 98 result. Run ID `194719fb-d591-426f-b0ef-f4d798e98359`; snapshot `8afdd1b3ec5077fa245c92c0953b908e57253e2daed159038a14230945043100`; master MP3 SHA `68900f1b94f29ef27c78e637d7300726798afa2e4fe292b610360666fe7322a0`; duration 753.870042 s; FFprobe/full fatal-error decode pass. Per-turn WPM 113.25 / 121.31, second turn HOLD by 1.31 WPM. Complete source sentence at end: «…для своего времени.»

Independent ASR is partial: first 54-word segment derived from the delivered MP3 produced 51 expected vs 52 recognized tokens at 0.9515 similarity; differences include «Жыл-был» and «Афет». Second 98-word segment was extracted from the final MP3 but the separate guarded ASR invocation ended with `RESOURCE_LEASE_EXPIRED` before yielding text. The final words are not independently ASR-confirmed. Human listening has not yet been performed. Take6e is diagnostic-only, not an accepted master.

Private package: [https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6e-20261230](https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6e-20261230). Full master: [https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6e-20261230?select=hippel-sections-01-04-opening-algenib-take6e.mp3](https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6e-20261230?select=hippel-sections-01-04-opening-algenib-take6e.mp3). §4 continuation: [https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6e-20261230?select=hippel-section04-continuation-take6e.mp3](https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6e-20261230?select=hippel-section04-continuation-take6e.mp3).

## Latest restore checkpoint — Take6e complete final-MP3 ASR diagnostic (2026-12-30)

The previous restore entry described Take6e ASR as partial because the second segment's guarded lease expired. That status is superseded: a later dedicated transcription-only run independently processed the exact delivered final MP3 end-to-end.

### End-to-end QA outcome

- Private Kaggle kernel: `zigomaro/hippel-take6e-final-mp3-independent-asr-qa`, version 5, terminal status `COMPLETE`.
- Run ID in the QA receipt: `1062530e-34bc-40e7-abb8-07c6ad06da71`.
- Asset SHA-256: `68900f1b94f29ef27c78e637d7300726798afa2e4fe292b610360666fe7322a0`; 15,079,244 bytes; decoded 18,092,881 PCM24 samples.
- 20/20 MP3-derived segments, four guarded `audiobooks` batches. Model `gemini-3.5-transcribe-live`, `ru-RU`, `VERBATIM`; no provider errors. Server `turn_complete` was not emitted, so each segment was settled after 8 seconds of quiet and identified that way.
- Alignment: 1,479 expected / 1,476 recognized tokens; similarity 0.968528 vs required 0.97; 1,431 equal tokens; 48 expected tokens within 36 replacement groups; zero pure inserts/deletes. Final ten words contiguous and exact; final word «времени» exact. Strict ASR gate FAIL.
- MP3 decode and exact sample coverage PASS. Signal PASS: peak −0.213 dBFS, RMS −16.867 dBFS, clipped samples 0, repeated exact one-second windows 0.
- Tempo across all 20 turns: 10 hard HOLD, 3 REVIEW, 7 preferred. HOLD turns and WPM: T5-05 121.50; T5-06 122.21; T5-08 147.77; T5-11 126.92; T5-13 132.80; T5-15 154.85; T5-16 137.22; T5-17 125.03; T5-18 122.81; T6E-02 121.31.
- Human listening: NOT PERFORMED.

### Current disposition

**Take6e remains diagnostic-only, not an accepted master.** The full ASR has superseded the old partial-ASR status, but it does not pass the strict 97% similarity gate; the whole-master pace gate is HOLD; human audition is pending. Do not alter the source text from ASR without editorial review and do not try to repair tempo with post-generation time stretching.

### Published QA evidence

Private dataset, status ready, version 1, contents verified with owner-authenticated Kaggle CLI:
https://www.kaggle.com/datasets/zigomaro/hippel-take6e-final-mp3-asr-qa-20261230

Separate private audio package:
https://www.kaggle.com/datasets/zigomaro/hippel-opening-take6e-20261230

### Transport, execution and cleanup

- The dedicated transport is the transcription-only `live_interaction.transcribe.run` adapter on commit `cbcba0b494f0eb33efec7e14864b8cc9c4cf9746`, not the generic speech-generation `provider.run`.
- Local test: `PYTHONPATH=python pytest tests/transcribe_test.py -q` => 11 passed.
- Four guarded sessions finished, and all 20 transcripts and sample/hash receipts were saved.
- The two temporary one-shot authority datasets `hippel-live-cipher-1062530e34` and `hippel-live-key-1062530e34` were deleted. Owner inventory queries returned `No datasets found` for both. The local staging directory was removed after best-effort overwrite and unlink of `secrets.enc` and `fernet.key`. The reusable QA kernel template has only the two audio dataset sources and the run-ID placeholder restored.
- No raw Google provider key was placed in the notebook or conversation.

## Addendum — production generation runner recovered and archived (2026-12-30)

Do not confuse the independent-ASR transport above with the production speech-generation transport. The ASR QA uses live_interaction.transcribe.run. The successful Take5/Take6e narration used a DevCoveer host-side runner, one ai_resource_control.run_guarded lease for consumer audiobooks, and one live_interaction.provider.run persistent Live WebSocket. The source of that runner had been left in the ephemeral RKB runtime workspace; it has now been archived byte-for-byte in the audio-books repository.

Canonical execution details and exact invocation are in [HOST-RUNNER EXECUTION RUNBOOK](../ops/EXECUTION_RUNBOOK_2026-12-30.md). Exact runner sources, preflight and Vault-bundle helper are under [books/hippel/ops/runners](../ops/runners/); the complete prepared Take7 inputs are under [books/hippel/ops/take7](../ops/take7/).

Verified historical source identities:
- Take5 host runner SHA-256: 1fb1c049edd2069bcda685c9587b6d41a05457b5316c996bc9b6462adb5914b4; run ID 52a0a2db-cc45-4227-b215-8b6efec8fd6f; 18/18 input and saved-audio receipts.
- Take6e continuation runner SHA-256: fec5465e20415ded37b140e3bab074c49eb855f88a67c28648617154a863a666; run ID 194719fb-d591-426f-b0ef-f4d798e98359; this appended §4 to the Take5 WAV and did not regenerate §§1–3.
- Vault-backed authority bundle helper SHA-256: bb308a80f69031bdae95209777495a2bd9468879dda8ee17692687f730896fcb. It writes only a short-lived encrypted AI Resource Control bundle plus a separate Fernet key; no provider key is copied to the host.

Current read-only authority preflight through the correct RKB project route on 2026-12-30: audiobooks enabled (concurrent/binding limits 1/1); gemini-3.8-live registered; six enabled numeric Gemini Live quota scopes. Kaggle CLI must be routed through project regional-knowledge-base (profile zigomaro), not invoked from idea-hub.

Take7 corrected speech input and 26-paragraph chunk map are now archived. Their source hashes are recorded in the execution runbook. No Take7 generation has been launched: Take5 is pinned to 18 turns / 1,350 words and Take6e is continuation-only. A new complete 26-turn Take7 runner and new immutable receipts are still required.
