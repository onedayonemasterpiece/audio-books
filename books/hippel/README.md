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

## Current best pilot — 2026-12-29

Two consecutive complete paragraphs (1–2; 121 words) were generated as **one text turn** in one persistent Google Gemini Live session with Algenib. This removed turn-to-turn pacing drift and avoided a stitched join. The native internal paragraph pause was measured in the PCM at approximately 700 ms (35.59–36.29 s at -48 dBFS).

The resulting MP3 is 64.00 s at 113.44 WPM. It passed ffprobe and full FFmpeg decode. Independent transcription of the final MP3 through Google Live (gemini-3.5-transcribe-live) recovered 121/121 words with 0.9917 sequence similarity; the final ten words are contiguous and the last word «порядку» is present. The only lexical ASR difference is «древнейших-придревнейших» → «древнейших-предревнейших». The surname «Розентали» was recognized correctly in this run.

<badge color="success">Machine checks passed</badge>

**Disposition: preferred machine-verified candidate; not yet accepted as final master.** Human audition for echo/doubled speech, timbre continuity, the naturalness of the internal pause and pronunciation remains outstanding. Do not start whole-book production before this and further paragraph-pair auditions are accepted.

Primary listening file: [Private Kaggle dataset — Hippel §2, Algenib, one turn](https://www.kaggle.com/datasets/zigomaro/hippel-2para-algenib-one-turn). Open file algenib-section-02-two-paragraphs.mp3. Dataset status is ready; authenticated read-back confirmed 11 files including the MP3 and QA evidence. The dataset remains private. Lossless WAV/FLAC masters remain in the DevCoveer run workspace because the larger Kaggle package exceeded its upload disk quota.

See the [one-turn machine-readable run receipt](runs/2026-12-29-two-paragraph-one-turn-native-live-qa.json) and [latest one-turn restore context](docs/RESTORE_CONTEXT_2026-12-29_ONE_TURN.md). The earlier split-turn comparison remains archived at [run receipt](runs/2026-12-29-two-paragraph-native-live-qa.json) and [private Kaggle dataset](https://www.kaggle.com/datasets/zigomaro/hippel-two-para-algenib-20261229); it was not selected because the first paragraph was slightly too fast.

## Production and editorial authority

For the current process, use these documents in order:

1. [Production workflow](docs/PRODUCTION_WORKFLOW.md) — mandatory source freeze, persistent Live, semantic chunking, pause, assembly, final-MP3 decode, independent Google Live ASR, human listening and rework gates.
2. [Editorial consistency ledger](editorial/CONSISTENCY_LEDGER.md) — approved spellings, cases, agreement, stress, proper names and open editorial questions. Current coverage is paragraphs 1–2 only.
3. [Quality criteria](docs/QUALITY_CRITERIA.md) — scored linguistic, narrator, acoustic, transcript and release criteria.
4. [Latest restore context](docs/RESTORE_CONTEXT_2026-12-29_ONE_TURN.md) — exact latest run state, hashes and outstanding actions.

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

Several earlier attempts exposed important failure modes: one long request accelerated near the end; separate sessions changed timbre; sentence-level segmentation created excessive joins; two separate paragraph turns had materially different pace; and a Rubber Band candidate was rejected by the owner (the post-generation processing had not been authorized). Preserve their receipts for learning, but do not use those candidates as the production baseline. The [production workflow](docs/PRODUCTION_WORKFLOW.md) records the lessons and current mandatory controls.
