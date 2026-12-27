# Hippel audiobook experiment

This branch isolates the first audiobook experiment for Theodor Gottlieb von Hippel's *Kreuz- und Querzüge des Ritters A bis Z* inside the general-purpose `audio-books` repository.

## Scope

- Russian working title: «Крест-накрест и вкривь-вкось. Похождения рыцаря от А до Я».
- First sample: § 2, «Семья» (422 whitespace-delimited words).
- Source of truth: [idea-hub translation](https://github.com/onedayonemasterpiece/idea-hub/tree/main/work/hippel-kreuz-und-querzue-ru).
- Pinned source commit: `dfd7a398b7518034274cb3a370b4afd9bf9a2c4f`; source blob: `ef7a70a9d4feec705f984fcb3ec89f888de2ed55`.
- The notebook embeds only this approved pilot excerpt verbatim because the source repository is private and Kaggle cannot fetch it anonymously. The full translation and scans are not copied.
- Experiment: text-in / native-audio-out through Gemini Live 1, with later comparison against conventional TTS.
- Runtime: private Kaggle notebook, launched through the secure DevCoveer runner.

## Kaggle execution

- Kernel: [zigomaro/hippel-gemini-live-audiobook-lab](https://www.kaggle.com/code/zigomaro/hippel-gemini-live-audiobook-lab).
- Notebook source: [hippel_live_voice_lab.ipynb](notebooks/hippel_live_voice_lab.ipynb).
- Metadata template: [kernel-metadata.json](notebooks/kernel-metadata.json). It intentionally has an empty `dataset_sources`; temporary refs are added only to a staged copy for each run.
- Secure launcher: [secure_kaggle_runner.py](tools/secure_kaggle_runner.py).

The launcher follows the established `events-bot` split-dataset pattern:

1. A trusted production process reads only the dedicated Live authority URL, service credential, and ledger ID. The six Google provider keys are **not** copied into Kaggle; they remain in Supabase Vault.
2. That process creates a Fernet-encrypted bundle. The local DevCoveer runner uploads two **private** datasets: one holds `secrets.enc` and the checksum-pinned private SDK wheel; the other holds only `fernet.key`.
3. A temporary copy of the kernel metadata attaches those datasets. The notebook decrypts the bundle in memory and calls Gemini only through `ai-resource-control` `run_guarded(consumer="audiobooks")`.
4. The runner waits for a confirmed terminal kernel status, downloads the output, deletes both datasets and verifies their disappearance from the authenticated Kaggle inventory. If the run outcome is unknown or still active, it deliberately retains the inputs rather than deleting data the kernel may still need.

No `GEMINI_API_KEY` Kaggle Secret is required. Do not copy raw `GOOGLE_API_KEY*` values or the authority service credential into notebook source, normal Git files, Kaggle logs, or plaintext datasets.

Example invocation from the trusted DevCoveer host after staging this branch's notebook folder:

```bash
python tools/secure_kaggle_runner.py \
  --kernel-path notebooks \
  --sdk-source /home/dev/projects/ai-resource-control-workloads-20261005 \
  --receipt runs/hippel-secure-preflight.json
```

The runner pins SDK source HEAD `f31738077dc4ad3f1e141a9eb252f84bce7d5379` and its wheel SHA-256 `da0658c71e3107f679ab984406571afecdb4d15f6e2f3cf6bdef086f6d5b1ea5`.

## Live admission — fail closed

The notebook checks the canonical authority before making any provider call:

- consumer `audiobooks` exists and is enabled with a one-session / one-binding local ceiling;
- model `gemini-live-1` is registered;
- the central capabilities advertise Vault-backed wrapped-key delivery;
- at least one enabled `gemini-live-1` policy row has numeric concurrency, token, starts-per-minute and starts-per-day limits.

The current production authority did **not** yet contain the `audiobooks` consumer or `gemini-live-1` model when this work was prepared. Draft [ai-resource-control PR #37](https://github.com/onedayonemasterpiece/ai-resource-control/pull/37) adds the consumer and model in a separate quota group but intentionally creates **no policy rows**. It has not been merged or applied to production. The old `gemini-live` policy numbers were evidenced for Gemini 3.8 Live and must not be copied to a different model without fresh quota evidence. Until an authorized deployment adds current model-specific numeric policies, the notebook writes a blocked preflight receipt and makes zero Google provider calls.

## Historical Kaggle run

Kaggle kernel version 2 completed as a preflight run. The selected §2 source was verified as 422 words in 8 paragraphs. That historic run used the old manual-secret check and reported `blocked_missing_kaggle_secret`; it generated no audio. See [the v2 run receipt](runs/2026-12-27-kaggle-v2-preflight.json). It is retained as historical evidence, not as the current credential workflow.

## Documents

- [Experiment plan](docs/EXPERIMENT_PLAN.md)
- [Quality criteria](docs/QUALITY_CRITERIA.md)
- [Restore context / working memory](docs/RESTORE_CONTEXT.md)

Do not copy the full translation, source scans, or private source datasets into this repository.
