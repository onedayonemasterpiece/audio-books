# Hippel audiobook experiment

This branch holds the audiobook production experiment for Theodor Gottlieb von Hippel's *Kreuz- und Querzüge des Ritters A bis Z*.

## Canonical source and pilot

- Russian working title: «Крест-накрест и вкривь-вкось. Похождения рыцаря от А до Я».
- Source repository: [onedayonemasterpiece/idea-hub](https://github.com/onedayonemasterpiece/idea-hub).
- Source file: work/hippel-kreuz-und-querzue-ru/parts/001.md.
- Pinned source commit: dfd7a398b7518034274cb3a370b4afd9bf9a2c4f.
- Source blob: ef7a70a9d4feec705f984fcb3ec89f888de2ed55.
- Pilot section: § 2, «Семья» (422 whitespace-delimited words / 8 paragraphs).
- Only approved excerpts are embedded in a run. Do not copy the full translation or source scans into this repository.

## Current pilot result — 2026-12-29

Two consecutive complete paragraphs (1–2; 121 words) were generated with Algenib in one persistent Google Gemini Live session and assembled as native PCM. The paragraph boundary has a measured 500 ms acoustic pause. The final MP3 fully decodes and passes independent Google Live transcription (gemini-3.5-transcribe-live): 121 expected / 121 recognized words, similarity 0.9835, final ten words contiguous, final word «порядку».

**Disposition: technical pass with pacing review; not accepted as final master.** Turn 1 measured 120.77 WPM (slightly above the 120-WPM review ceiling); turn 2 measured 112.90 WPM. ASR produced two unresolved pronunciation ambiguities («придревнейших» → «предревнейших», «Розентали» → «резентали»). Human audition for echo/doubled audio, timbre continuity and natural joins has not been recorded. No post-generation tempo changes were applied.

See the [machine-readable run receipt](runs/2026-12-29-two-paragraph-native-live-qa.json) and [two-paragraph restore context](docs/RESTORE_CONTEXT_2026-12-29_TWO_PARAGRAPH.md). The private [Kaggle audio and QA dataset](https://www.kaggle.com/datasets/zigomaro/hippel-two-para-algenib-20261229) is now published with status ready; the authenticated file-list read-back confirmed the MP3, FLAC, WAV master, both native turn WAVs and all evidence files. The dataset remains private.

## Production and editorial authority

For the current process, use these documents in order:

1. [Production workflow](docs/PRODUCTION_WORKFLOW.md) — mandatory source freeze, persistent Live, chunking, pause, assembly, final-MP3 decode, independent Google Live ASR, human listening and rework gates.
2. [Editorial consistency ledger](editorial/CONSISTENCY_LEDGER.md) — approved spellings, cases, agreement, stress, proper names and open editorial questions. Current coverage is paragraphs 1–2 only.
3. [Quality criteria](docs/QUALITY_CRITERIA.md) — scored linguistic, narrator, acoustic, transcript and release criteria.
4. [Latest restore context](docs/RESTORE_CONTEXT_2026-12-29_TWO_PARAGRAPH.md) — exact latest run state, hashes and outstanding actions.

The production workflow supersedes older experimental instructions where they conflict. In particular:
- use whole paragraphs / adjacent semantic groups in one persistent Algenib Live session, not a new connection per fragment or one turn per sentence;
- never use Rubber Band or any post-generation tempo change without explicit owner authorization;
- always transcribe the final encoded MP3 independently through Google Live and verify the last ten words and final word;
- never mark a take accepted without a full human acoustic audition for echo, doubling, voice consistency and joins.

## Repository and secure execution

- Branch: book/hippel.
- Notebook: [hippel_live_voice_lab.ipynb](notebooks/hippel_live_voice_lab.ipynb).
- Metadata template: [kernel-metadata.json](notebooks/kernel-metadata.json); keep dataset_sources empty in Git and inject run-scoped private refs only into a staged copy.
- Secure Kaggle runner: [secure_kaggle_runner.py](tools/secure_kaggle_runner.py).
- Historical run records: [runs/](runs/).

Canonical Google provider keys remain in the managed Vault-backed authority path; do not copy credentials into notebooks, Git, datasets, or logs. For Hippel Kaggle operations, use the profile-correct DevCoveer route for the intended owner and verify every upload by authenticated inventory read-back. The successful two-paragraph pilot was run through the guarded Live host runner, not a Kaggle kernel.

## Historical and rejected experiments

Several earlier attempts exposed important failure modes: one long request accelerated near the end; separate sessions changed timbre; sentence-level segmentation created excessive joins; and a Rubber Band candidate was rejected by the owner (the post-generation processing had not been authorized). Preserve their receipts for learning, but do not use those candidates as the production baseline. The [production workflow](docs/PRODUCTION_WORKFLOW.md) records the lessons and current mandatory controls.
