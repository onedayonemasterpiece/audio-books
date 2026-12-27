# Audio Books

A shared workspace for experiments and production workflows that turn books into high-quality audiobooks.

## Project organization

- `main` contains repository-wide conventions and reusable infrastructure.
- Book-specific experiments live on isolated branches, for example `book/hippel`.
- A book branch may contain source references, editorial preparation, voice experiments, notebooks, processing scripts, quality reports, and generated-audio manifests.
- Keep source texts and scans in their authoritative repositories or datasets; reference exact revisions and checksums rather than duplicating large source collections.

## Quality principles

Audio quality is editorial, linguistic, and acoustic. Every book workflow should preserve a traceable source passage, a reviewed read-aloud script, generation settings, audio outputs, and human listening notes. Never mark a passage approved based only on successful API execution.

## Secrets and generated media

Do not commit API keys, personal credentials, or private source material. Store runtime credentials in Kaggle Secrets or another managed secret store. Keep large audio outputs in private Kaggle outputs or object storage; commit only small samples when licensing and repository policy allow.
