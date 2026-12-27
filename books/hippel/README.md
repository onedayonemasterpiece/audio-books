# Hippel audiobook experiment

This branch isolates the first audiobook experiment for Theodor Gottlieb von Hippel's *Kreuz- und Querzüge des Ritters A bis Z*.

## Scope

- Russian working title: «Крест-накрест и вкривь-вкось. Похождения рыцаря от А до Я».
- First sample: § 2, «Семья» (422 words in the pinned translation).
- Source of truth: [idea-hub translation](https://github.com/onedayonemasterpiece/idea-hub/tree/main/work/hippel-kreuz-und-querzuege-ru).
- Experiment: text-in / native-audio-out through Gemini Live 1, with later comparison against conventional TTS.
- Runtime: private Kaggle notebook. Credentials are read from Kaggle Secrets and never stored in Git.

## Quick start

1. Open the [Kaggle notebook](notebooks/hippel_live_voice_lab.ipynb).
2. Add a Kaggle Secret named **GEMINI_API_KEY**. Never put the value in a notebook cell or Git.
3. Enable Internet so the notebook can install google-genai and fetch the pinned translation.
4. Run all cells. The first generation uses gemini-live-1 and the selected voice.
5. Listen to the WAV, review the output transcript, and complete the listening rubric before marking the sample accepted.

## Documents

- [Experiment plan](docs/EXPERIMENT_PLAN.md)
- [Quality criteria](docs/QUALITY_CRITERIA.md)
- [Restore context / working memory](docs/RESTORE_CONTEXT.md)

Do not copy the full translation, source scans, or private source datasets into this repository.
