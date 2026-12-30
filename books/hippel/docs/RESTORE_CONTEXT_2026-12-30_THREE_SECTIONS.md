# Restore context — Hippel §§1–3, 2026-12-30

## Current outcome

**Editorial preparation: complete and committed. Audio generation: blocked / not accepted.**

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
- FLAC SHA-256: `0f730a38ea82484c0c16b02b507cea13a6a3e26d5be3ffa23`.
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
