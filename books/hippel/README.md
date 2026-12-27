# Hippel audiobook experiment

This branch isolates the first audiobook experiment for Theodor Gottlieb von Hippel's *Kreuz- und Querzüge des Ritters A bis Z* inside the general-purpose `audio-books` repository.

## Scope

- Russian working title: «Крест-накрест и вкривь-вкось. Похождения рыцаря от А до Я».
- First sample: § 2, «Семья» (422 whitespace-delimited words).
- Source of truth: [idea-hub translation](https://github.com/onedayonemasterpiece/idea-hub/tree/main/work/hippel-kreuz-und-querzue-ru).
- Pinned source commit: `dfd7a398b7518034274cb3a370b4afd9bf9a2c4f`; source blob: `ef7a70a9d4feec705f984fcb3ec89f888de2ed55`.
- The notebook embeds only this approved pilot excerpt verbatim because the source repository is private and Kaggle cannot fetch it anonymously. The full translation and scans are not copied.
- Experiment: text-in / native-audio-out through Gemini Live 1, with later comparison against conventional TTS.
- Runtime: private Kaggle notebook. Credentials are read from Kaggle Secrets and never stored in Git.

## Kaggle

- Kernel: [zigomaro/hippel-gemini-live-audiobook-lab](https://www.kaggle.com/code/zigomaro/hippel-gemini-live-audiobook-lab).
- Notebook source: [hippel_live_voice_lab.ipynb](notebooks/hippel_live_voice_lab.ipynb).
- Metadata for reproducible `kaggle kernels push`: [kernel-metadata.json](notebooks/kernel-metadata.json).
- Before generating audio, add a Kaggle Secret named **GEMINI_API_KEY**. Do not put its value in a notebook cell, output, or Git.
- Enable Internet so the notebook can install `google-genai` and call the Live API.
- From the repository root, push this notebook with `kaggle kernels push -p books/hippel/notebooks`.

## Current run status

Kaggle kernel version 2 completed successfully as a preflight run. The selected §2 source was verified as 422 words in 8 paragraphs. Audio generation is currently blocked because the Kaggle Secret `GEMINI_API_KEY` was not present; no audio file was produced yet. [Run receipt](runs/2026-12-27-kaggle-v2-preflight.json).

## Documents

- [Experiment plan](docs/EXPERIMENT_PLAN.md)
- [Quality criteria](docs/QUALITY_CRITERIA.md)
- [Restore context / working memory](docs/RESTORE_CONTEXT.md)

Do not copy the full translation, source scans, or private source datasets into this repository.
