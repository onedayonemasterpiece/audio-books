# Restore context — Hippel §2 two-paragraph one-turn pilot

**Last updated:** 2026-12-29  
**Canonical repository:** oneday.../audio-books  
**Branch:** book/hippel  
**Current machine-verified candidate:** run 0debd5e5-9e94-478d-b6ba-d2204b998282  
**Primary workflow:** PRODUCTION_WORKFLOW.md  
**Editorial ledger:** ../editorial/CONSISTENCY_LEDGER.md  
**Machine-readable receipt:** ../runs/2026-12-29-two-paragraph-one-turn-native-live-qa.json

## 1. Current best candidate

Private Kaggle dataset: https://www.kaggle.com/datasets/zigomaro/hippel-2para-algenib-one-turn  
Status: ready; authenticated file-list read-back confirmed 11 files including the MP3 and all QA reports. The dataset is private.

Primary file: algenib-section-02-two-paragraphs.mp3, 1,281,644 bytes, SHA-256 9861912391170542ffe5b32741f347caf3b0185a7c4155aada49a510aa469ea1, duration 64.00 seconds, mono 24 kHz. Click the dataset page and open/download that MP3.

Run 0debd5e5-9e94-478d-b6ba-d2204b998282 produced both adjacent paragraphs (1–2, 121 words) in one single text turn, one guarded lease and one persistent Gemini Live WebSocket. Configured voice: Algenib. The model was asked for a continuous even literary pace and a natural pause at the paragraph separator. No audio stitching or post-generation processing was used.

Measured rate: 113.44 words/minute, within the preferred 100–115 WPM range. PCM analysis found a native low-energy gap at 35.59–36.29 seconds, about 700 ms at -48 dBFS (about 720 ms at -42 dBFS). This is measurable silence inside the generated stream; human-perceived naturalness still needs listening.

The WAV master and sole native turn WAV are byte-identical at PCM level. There are no joins, crossfades, silence insertions or speed changes. The single-turn PCM contains 176 provider audio packets / 3,072,000 bytes. The event trace records one ready event, one server turn_complete, one generation_complete, no reconnects, and no provider error/input-dropped events.

## 2. Final MP3 post-control

Independent Google Live transcription model: gemini-3.5-transcribe-live, run against the final encoded MP3 (not the generation transcript).

- Expected / recognized: 121 / 121 words.
- Normalized word-sequence similarity: 0.9917.
- The final ten expected words are present contiguously.
- Last expected and recognized word: «порядку».
- Only lexical ASR difference: «древнейших-придревнейших» was recognized as «древнейших-предревнейших». This remains a likely ASR/pronunciation ambiguity, not a confirmed generation error.
- The family name «Розентали» was recognized correctly in this run.
- Case and punctuation differences such as «Божьей/божьей», «Новый/новый», and «а также/А также» are transcription formatting, not lexical omissions.
- ffprobe confirms an MP3, mono, 24 kHz, 64.00 seconds. Full FFmpeg decode with error-fatal mode succeeded; decoded duration is also 64.00 seconds.

The encoded MP3's ending is not truncated according to these independent checks. This is stronger evidence than the generator's own transcript, but does not detect echo/doubling or judge voice naturalness.

## 3. Editorial decisions

The approved source is oneday.../idea-hub, commit dfd7a398b7518034274cb3a370b4afd9bf9a2c4f, path work/hippel-kreuz-und-querzue-ru/parts/001.md, blob ef7a70a9d4feec705f984fcb3ec89f888de2ed55.

The only script adjustment was stress markup: ева́нгели́ческо-лютера́нскому → евангели́ческо-лютера́нскому. No lexical text was changed. The two-paragraph script SHA-256 is f58d045c328bb9661522ea059325c15f7b7d5b811ddbc580b23f0cdaa8768db3.

Consistency review is limited to paragraphs 1–2:
- Семейство is neuter singular: принадлежало, считало, осталось agree.
- Розентали refers to plural family members; они, желали, предпочитали, являются agree in plural.
- принадлежащими agrees with христианами in instrumental plural.
- Ветхий Завет / Новый Завет capitalization is recorded.
- древнейших-придревнейших remains a rare expressive compound; do not normalize it to предревнейших.
- Стоило зайти речи о Новом Завете remains an open style question, not silently rewritten.

Read and extend the editorial ledger before working on later paragraphs. This pilot does not establish that the remaining six paragraphs or the whole book have been editorially checked.

## 4. Previous takes and decision

- Run 08bafa89-0c04-49f5-846b-7c572983f8b1: two separate turns, 120.77 / 112.90 WPM; rejected for marginal first-turn overspeed and extra turn join. Its dataset is https://www.kaggle.com/datasets/zigomaro/hippel-two-para-algenib-20261229.
- Run 409156d0-46ef-4617-8fa3-512c624c7356: two separate turns, 91.41 / 113.09 WPM, +23.72% drift; rejected for uneven pacing.
- Current run 0debd5e5-9e94-478d-b6ba-d2204b998282: one turn with both paragraphs, 113.44 WPM, measured native ~700ms paragraph pause, independent MP3 ASR pass; preferred machine-verified candidate.
- A prior full-section six-block sample accelerated to 142.37 WPM on its last block; it was not accepted.
- The user's rejected Rubber Band/time-stretch experiment was not authorized. Never repeat any post-generation tempo changes unless explicitly authorized.

## 5. Outstanding human gate

No full human acoustic audition has been recorded. Still UNKNOWN:
- echo/doubled speech or phase artifacts inside generated audio;
- whether Algenib's timbre sounds stable and natural;
- whether the 700-ms silent interval sounds musically/literarily natural;
- actual pronunciation quality of «древнейших-придревнейших».

Do not call this file the final master until a human listener listens to the entire MP3 and records timestamped observations. The ASR and machine audio checks are not a substitute for listening.

## 6. Stored artifacts and publication limits

Kaggle dataset contains the compressed deliverables and evidence:
- MP3, frozen source script, generation manifest, synthesis transcript (diagnostic only);
- independent Google Live ASR JSON/text;
- MP3 ffprobe/full-decode verification;
- PCM/pause post-control audit;
- provider event trace and asset index.

The lossless WAV (3,072,044 bytes, SHA-256 bdb9cd77cb493c5f390921848298ee6f09dbfe6adc1a353524a82378da8d7099) and FLAC (1,899,197 bytes, SHA-256 271a89898a9be533d2d8f64b3de43859ea3888bb4035992fdf1bbebb30bca5ee) remain in the DevCoveer run workspace. A larger Kaggle upload including both lossless formats returned Disk quota exceeded; the compact MP3+QA package was successfully published and read back.

Runtime output directory:
.devcoveer/runtime-tmp/hippel-secure-zigomaro-20261227/two-paragraphs-native-live-one-turn-20261229/Algenib/

The runner used one persistent Gemini Live session and is located in the scratch RKB project, not in this canonical audiobook repository. The canonical process, editorial ledger, run receipt and restore context have been committed here.

## 7. Next work

1. Obtain human listening notes for this exact MP3 and record timestamps, especially around the native pause at approximately 35.6 seconds and the phrase «древнейших-придревнейших».
2. If the owner accepts its acoustics and pronunciation, keep this one-turn paragraph-pair method as the production baseline.
3. Before generating paragraphs 3–4, extend the consistency ledger with new names/terms/cases/stress decisions. Check agreement, verb government, participle agreement and punctuation on the new text; freeze a new script SHA.
4. Generate the next contiguous pair in one persistent Algenib session and run all mandatory post-control steps in PRODUCTION_WORKFLOW.md on the final MP3.
5. Do not start whole-book production until multiple contiguous paragraph pairs pass the same editorial, ASR, pace and human-acoustic gates.
