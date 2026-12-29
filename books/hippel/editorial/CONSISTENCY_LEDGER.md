# Editorial consistency ledger — Hippel §2 «Семья»

**Ledger version:** 1.0  
**Last reviewed:** 2026-12-29  
**Scope reviewed:** §2, paragraphs 1–2 only (121 whitespace-delimited words).  
**Canonical source:** oneday onemasterpiece/idea-hub, commit dfd7a398b7518034274cb3a370b4afd9bf9a2c4f, file work/hippel-kreuz-und-querzue-ru/parts/001.md, blob ef7a70a9d4feec705f984fcb3ec89f888de2ed55.  
**Stress-read script SHA-256:** f58d045c328bb9661522ea059325c15f7b7d5b811ddbc580b23f0cdaa8768db3.

This ledger is the book-level authority for repeated names, terms, grammatical forms and pronunciation cues. Entries added for the first two paragraphs must be reused consistently in later sections, unless stronger source evidence requires a documented revision. Do not silently change the canonical lexical text.

## 1. Approved terminology and orthography

| Entry | Canonical form | Rule / note | Status |
|---|---|---|---|
| Biblical book | Ветхий Завет | Capitalize both words when naming the biblical canon. | approved |
| Biblical book | Новый Завет | Capitalize both words when naming the biblical canon. | approved |
| Family name | Розентали | Preserve the exact surname spelling from the source. It is an indeclinable family-name form here; predicates and participles referring to the family are plural. | approved; pronunciation check open |
| Compound adjective | евангели́ческо-лютера́нский; евангели́ческо-лютера́нскому | Stress the first component on -ли́- and the second on -ра́-. The compound is written with a hyphen. | approved; stress correction applied |
| Religious phrase | таинство святого крещения | Keep the lowercase common-noun construction and case as in the pinned source. | approved |
| Religious phrase | таинство святого обрезания | Keep parallel syntax and lowercase common-noun construction. | approved |
| Literary intensifier | древнейших-придревнейших | Preserve the unusual expressive compound and hyphen. Do not normalize to «предревнейших» or split it. | approved lexical form; pronunciation check open |
| Key phrase | старого исповедания | Preserve source wording; do not modernize without editorial decision. | approved |

## 2. Stress and pronunciation decisions

### Corrected: евангели́ческо-лютера́нскому

The earlier cue «ева́нгели́ческо-лютера́нскому» carried an erroneous extra stress mark on the first syllable. The approved cue is «евангели́ческо-лютера́нскому». The standard dictionary form is евангели́ческий; the compound's second component is лютера́нский. The read script was corrected before the 2026-12-29 two-paragraph generation. No lexical word was changed.

References:
- Грамота.ру, словарная статья «евангелический»: https://gramota.ru/meta/evangelicheskiy
- Грамота.ру, словарная статья «евангелическо-лютеранский»: https://gramota.ru/meta/evangelichesko-lyuteranskiy
- Иванова, орфоэпический словарь (entry «евангелический»): https://gramota.ru/meta/evangelicheskiy

### Open pronunciation check: Розентали

The first split-turn candidate's independent transcription returned «резентали», while the approved text and same-session transcript had «Розентали». The preferred one-turn candidate's independent transcription returned «Розентали» correctly. This shows the first mismatch may have been ASR-specific; it is not evidence that the preferred take is wrong. Keep the written form «Розентали». Actual vowel quality still needs human listening before approving the take; do not mark a phonetic correction from an isolated ASR error.

### Open pronunciation check: древнейших-придревнейших

Independent ASR returned «древнейших предревнейших». The frozen script has «древнейших-придревнейших». This is a rare expressive intensifier. Keep the source spelling; check the initial consonant cluster and stress by listening. Do not replace the literary intensifier based on ASR alone.

## 3. Grammar and agreement map

| Source construction | Agreement / government | Review decision |
|---|---|---|
| «Семейство его принадлежало…» | «семейство» is neuter singular; «принадлежало» is correctly neuter singular. | correct |
| «Считало ли оно… осталось семейной тайной» | «оно» refers to «семейство»; both «считало» and «осталось» agree in neuter singular. | correct |
| «Розентали желали… они… предпочитали… не желали и не могли… являются» | The family name denotes plural family members; plural verbs and pronoun «они» are consistent. | correct |
| «людьми Завета Ветхого» | Instrumental plural after «числиться людьми»; retain source order. | correct |
| «принадлежащими к… христианами…» | «принадлежащими» is instrumental plural and agrees with «христианами». | correct |
| «евангелическо-лютеранскому церковному порядку» | Dative masculine singular phrase; adjective and noun agree. | correct after stress correction |

The agreement map is validated for paragraphs 1–2 only. Do not infer that later paragraphs or the whole book have been checked.

## 4. Open stylistic/editorial question

**«Стоило зайти речи о Новом Завете…»** — retain exactly as in the pinned source for this take. The construction deserves a separate literary-editor review for idiomaticity and intended historical/authorial style. Do not silently replace it with «зашла речь о…», «стоило зайти разговору о…» or another paraphrase. Any proposed lexical/syntactic change must be logged with before/after text and source/editor rationale, then approved as a new script revision.

## 5. Rules for extending the ledger to the rest of the book

1. Add each recurring person/family name with nominative form, attested inflected forms (if any), grammatical gender/number, declension policy and stress.
2. Add recurring biblical, theological, historical and legal terms with exact capitalization, spelling, pronunciation and approved equivalents.
3. For each tricky sentence, record antecedents, predicate agreement, participle agreement and case government; never rely only on an automated grammar checker.
4. Keep two distinct layers: canonical lexical text and pronunciation markup. A correction to stress does not mutate lexical wording; a real text correction creates a new lexical revision and checksum.
5. Every ledger edit increments the version and is referenced by the run receipt. A change to a previously recorded decision must explain why and identify all affected generated audio ranges.
6. Treat ASR disagreements as verification tasks, not automatic editorial corrections.

## 6. Changes made for the 2026-12-29 sample

- Removed the extraneous acute accent before «евангели́ческо-лютера́нскому».
- No case endings, gender/number agreement, lexical tokens, punctuation or sentence order were intentionally changed.
- The resulting two-paragraph script contains 121 whitespace-delimited words and has SHA-256 f58d045c328bb9661522ea059325c15f7b7d5b811ddbc580b23f0cdaa8768db3.
- The first split-turn candidate's independent MP3 ASR produced two substitutions: «придревнейших» → «предревнейших» and «Розентали» → «резентали». The preferred one-turn candidate retained only the compound mismatch («придревнейших» → «предревнейших»); it recognized «Розентали» correctly. Both runs preserved 121/121 words with no omissions, additions or reordering. The compound remains an ASR/pronunciation ambiguity requiring human listening, not an automatic lexical correction.
