# Editorial consistency ledger — Hippel §§1–3 «Имя», «Семья», «Родословное древо»

**Ledger version:** 1.3  
**Last reviewed:** 2026-12-30 (complete Take5 final-MP3 ASR QA)  
**Current expanded scope:** §§1–3, 24 paragraphs and 1,350 whitespace-delimited words. Historical notes below retain their narrower per-run scope.  
**Canonical source:** oneday onemasterpiece/idea-hub, commit dfd7a398b7518034274cb3a370b4afd9bf9a2c4f, file work/hippel-kreuz-und-querzue-ru/parts/001.md, blob ef7a70a9d4feec705f984fcb3ec89f888de2ed55.  
**Current §§1–3 stress-read script SHA-256:** 23450ea30af71561f48a8240c0a2d9c9ef5714a4ea802d27cd5cb1209cf93c3f.  
**Raw §§1–3 source slice SHA-256:** 434d87305a91feb3b5fa8b4f30ad4906980db4604393a0ed1a32d8e2bbbfff02.  
**Current 18-turn chunk-map SHA-256:** e743e16ead67bb56f9b38a25c3fb9de8c1224f15db3fa3cf6a6976a432f5d3ae.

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


## 7. Expanded editorial review — §§1–3 (2026-12-30)

**Scope:** §1 «Имя» (83 words, 1 paragraph); §2 «Семья» (422 words, 8 paragraphs); §3 «Родословное древо» (845 words, 15 paragraphs). Total: 1,350 words in 24 paragraphs. §4 «Легенда» and translator's notes are excluded.

The pinned source is still the exact `idea-hub` commit and blob named above. The working read script was checked against the source after removing only acute stress marks and Markdown emphasis. Result: lexical text unchanged; no words, sentence order, case endings or punctuation were intentionally rewritten. Script SHA-256: `23450ea30af71561f48a8240c0a2d9c9ef5714a4ea802d27cd5cb1209cf93c3f`. Raw source slice SHA-256: `434d87305a91feb3b5fa8b4f30ad4906980db4604393a0ed1a32d8e2bbbfff02`.

### §1 «Имя»

- Preserve the source's Russian letter names in `А.Б.В.` and `Э.Ю.Я.`; do not pronounce them as English letter names or read them as lexical words. This is a narrator instruction, not a lexical change.
- Treat the masculine singular antecedent (the baron/knight/hero) consistently: masculine singular participles and predicates referring to him must agree with that antecedent.
- Preserve the source's short, deliberately emphatic naming construction and its punctuation; do not expand it into explanatory prose.
- If the initialism's intended letter-name reading differs from Russian alphabet names, record the correction explicitly before changing the audio script.

### §2 «Семья» — extended agreement coverage

Retain the decisions for paragraphs 1–2 recorded above and extend them to all eight paragraphs:

| Construction / referent | Agreement or editorial rule |
|---|---|
| «семейство», «оно» | Neuter singular: forms such as «считало», «осталось» agree with «семейство». |
| «Розентали», «они» | The family members are plural in this passage: predicates and participles referring to them remain plural. Preserve all source inflections of «Розенталь» / «Розентали» and «Розенхааль» as written; do not impose a new declension policy mid-text. |
| «принадлежащими … христианами» | Instrumental plural participle agrees with instrumental plural «христианами». |
| «молодой отпрыск», «он» | Masculine singular forms referring to the young male descendant remain masculine singular. |
| «пожилые дамы», «молодые дамы» | Feminine plural reference; keep plural agreement in all dependent predicates and participles. |
| «ни дамы, ни господа» | Preserve the coordinated plural subject and source predicate; do not regularize by changing the source wording. |

The construction «Стоило зайти речи о Новом Завете…» remains a pinned stylistic question: retain verbatim in this take and do not silently paraphrase it.

### §3 «Родословное древо» — extended grammar and syntax review

| Construction / referent | Agreement or editorial rule |
|---|---|
| «древо», «оно» | Neuter singular: «имело», «хранилось», «изготовлено» and other predicates that refer to the tree remain neuter singular. |
| «таблица», «она» | Feminine singular: forms such as «носила» agree with «таблица». |
| «ветвь» | Feminine singular: forms such as «именовалась» / «звалась» agree with «ветвь». |
| Four assessor barons | Plural predicates and participles referring to the four men remain plural. |
| «каждый из ящичных господ» | Singular distributive head «каждый» governs singular predicate «имел». |
| «коллегия» | Feminine singular: «постановит» agrees with «коллегия». |
| «из рода вышло четыре ветви» | Preserve the source's quantitative construction; the neuter singular past verb is acceptable with this quantity construction. |
| «две трети … были горбаты» | Plural agreement is retained with the human semantic antecedent. |
| «средний замок … превосходивший … требовавший» | Both masculine singular participles modify «замок». |
| «ключа, который … именовали» | «который» refers to «ключ»; preserve the source's construction and impersonal plural «именовали». |

The long parenthetical structure ending in the narrator's «оставлю без ответа» is intentional and should remain intact. Do not lose the main clause while reading through the insertion.

### Terminology, stress and pronunciation watchlist for §§1–3

| Entry | Working reading / handling | Status |
|---|---|---|
| «Сет Кальвизий» | Working cue: «Се́та Кальви́зия». Preserve the source name and inflection; listen-check both vowels before a final pronunciation sign-off. | provisional |
| `Seniori Familiae` | Preserve the Latin phrase in both occurrences. Do not translate, anglicize or add words. | exact Latin stress remains open |
| «циркумфлекс» and derivatives | Working cue: циркумфле́кс; keep one form throughout. | provisional stress cue |
| «камергерский» | Working cue: камерге́рский. | provisional stress cue |
| «асессор» and forms | Working cue: асе́ссор; preserve the source's inflected forms. | provisional stress cue |
| «шёффенов» | Preserve the source spelling with ё; do not normalize it to «шеффенов» or another form. | stress / historical pronunciation open |
| «замо́к» / «замки́» / «замко́в» | Distinguish singular «замо́к» (lock) from the plural forms; preserve the author's lock/chest wordplay. | editorial distinction |
| `5741` | Working spoken form: «пять тысяч семьсот сорок один»; do not digit-read it as separate numerals. | narrator cue; source context retained |

These stress cues are a working pronunciation layer, not a claim that every proper name has been independently validated by a specialist dictionary. Open items must be checked in the actual recording; do not "correct" the pinned lexical source based solely on ASR.

### Chunking plan for read-aloud delivery

The 24 paragraphs are grouped into 18 sequential whole-paragraph turns. Each source paragraph appears exactly once, in source order; no sentence or paragraph is split. Each turn is 31–107 words after the paragraph-4/5 split in §2. The target is a single guarded Live session with one fixed Algenib voice. This chunk map is a transport/pacing choice only; it does not change literary paragraphing.

### Audio acceptance status for this editorial revision

Editorial preparation and source-fidelity checks are complete; audio acceptance is **not** complete. Three test runs were stopped after per-turn pacing checks failed; a later guarded run was rejected with `RESOURCE_CONSUMER_BUSY` before provider audio started. No final MP3 or complete three-section take is associated with this ledger revision. Do not cite this editorial update as proof that an audio master exists or has passed listening review. Human audition remains mandatory for timbre, echo/doubling, pauses and proper-name pronunciation.


## 8. Independent ASR findings for the partial §§1–3 preview (2026-12-30)

**This is an audio diagnostic, not a change to the canonical lexical source.**

The final preview MP3 (SHA-256 `ef92017bf03b77cfacf1b7f126b722260f5759ee021c9b6463da62635e942c71`) was independently transcribed by Google Live `gemini-3.5-transcribe-live` using 11 sequential guarded ASR inputs, one per preserved generation WAV. All 11 transcripts were received and saved. The earlier attempt to transcribe the whole 7:54.8 MP3 in a single ASR request stopped mid-§2 and is explicitly rejected as incomplete.

The combined per-turn ASR alignment reports 848 expected normalized tokens and 840 ASR normalized tokens, sequence similarity 0.9727, 0 deletions, 0 insertions and 17 substitution groups. The final ten words are contiguous and exact; final word «господами» is present. The token-count delta is principally caused by the model fusing initialisms «А.Б.В.» and «Э.Ю.Я.» into single tokens. The word-diff evidence is saved in `evidence/independent-google-live-asr-word-diff.json` in the private Kaggle dataset linked from the restore context.

### ASR substitutions to retain as review items

| Canonical source | Independent ASR rendering | Editorial handling |
|---|---|---|
| «А.Б.В.» / «Э.Ю.Я.» | «АБВ» / «ЭЮЯ» | Segmentation difference: ASR fuses Russian letter names into one token. Check spoken individual letter names in audio; do not rewrite source. |
| «древнейших-придревнейших» | «древнейших-предревнейших» | Keep canonical expressive compound; verify consonant and stress by listening. |
| «Розентали» | «розентальцы» | High-priority pronunciation check. Keep source form until human review. |
| «Розенталей» | «розенталии» / «Розенталий» | High-priority inflection/pronunciation check. Keep source declension. |
| «таинство» / «таинству» | opposite case endings at two occurrences | Check actual spoken endings; do not infer correct case from ASR alone. |
| «Seniori Familiae» | Cyrillic phonetic renderings («синьори Фамильяйя», «сеньоры фамиля») | Latin phrase is present in both occurrences but pronunciation and Latin stress require specialist/human audition. |
| «Сет Кальвизий» | «Сэт Кальвизия» | Check the first vowel and surname in audio. |
| «Ноевого» | «Ноева» | Check case/inflection against exact source sentence. |
| «триста / пятьдесят / тридцать» | «300 / 50 / 30» | ASR numeric formatting, likely semantically equivalent; confirm by listening, not source mutation. |
| «Божия» | «Божьего» | ASR case/form substitution; check audio and exact syntax. |

Other differences include punctuation, capitalization, quote marks and segmentation. These findings do **not** license silent lexical normalization. Every source form stays canonical unless a human editor approves a documented text revision.

### Acceptance boundary

The per-turn ASR confirms no aligned deleted or inserted word spans and confirms all segment endings, but some substitutions remain. This is not a human listening sign-off. The partial audio also still contains hard tempo failures (144.88 WPM in §2 paragraph 8; 121.90 WPM in §3 paragraphs 4–5), omits the last nine paragraphs of §3, and has not been auditioned by a human for timbre, echo/doubling, pauses or rare-name pronunciation. Do not mark the audio master accepted.


### Sample-level boundary check for the partial preview

The 11-turn diagnostic's ten joins were measured in PCM16:
- all ten gaps equal their configured targets (500 ms within a section; 900 ms between §§1/2 and §§2/3);
- boundary endpoint samples are at/near zero (last sample before each gap is zero; first after the gap is at most 28 absolute PCM16 units);
- no exact repeated one-second windows were found, and the assembly reconstruction is byte-identical to the saved preview WAV.

These measurements lower the risk of a mechanical splice discontinuity, but they do not prove that the pause sounds natural or that a click/echo is imperceptible. Human acoustic review remains open.


## 5. Take5 independent-ASR auditory review queue (2026-12-30)

The following are **ASR observations from the complete Take5 final MP3**, not editorial corrections and not proof that the narrator spoke the ASR variant. Keep every source form unchanged until direct audio review. Source text remains frozen at SHA-256 `23450ea30af71561f48a8240c0a2d9c9ef5714a4ea802d27cd5cb1209cf93c3f`.

| Source text | Independent final-MP3 ASR | Required review |
|---|---|---|
| древнейших-придревнейших | древнейших-предревнейших | Rare compound; listen for the initial consonant and stress. Preserve the source form. |
| считало | считала | Check audible ending against neuter-singular «семейство / оно» agreement. Do not change grammar to fit ASR. |
| новый | новые | Check adjective ending / ASR number ambiguity in context. |
| казалось | оказалось | Check the initial vowel and lexical identity. |
| Божия | божьего | Check form, stress and possible ASR normalization. |
| Seniori Familiae | phonetic Cyrillic «синьоры фамильяие» | Latin pronunciation needs specialist/editorial listening; retain Latin spelling. |
| Сет Кальвизий | Сэт Кальвизий | Check vowel quality; retain canonical Russian spelling unless approved. |
| ноевого | ноева | Check declension / vowel and source context. |
| поэтому | подобным образом | Potential lexical substitution (one-to-two tokens); high-priority listen. |
| ящичных | ящечных | Check consonant cluster and vowel; preserve the pinned source form pending listening. |
| галуны | галоны | Check the historical term and its stress; preserve source form. |
| Розенхааль | розенхаль | Proper-name vowel / length ambiguity; check with the same book-wide pronunciation cue. |
| иногда (two occurrences) | инок да | Likely ASR word-boundary split; listen to both occurrences. |
| циркумфлексерами | циркумфлексами | Check inflection and full word ending. |
| циркумфлексеры | циркумфлексы | Check plural ending and articulation. |
| без (two occurrences) | бес / бэс | Homophony; do not infer a lexical change from ASR alone. |
| велит им | велитым | Likely boundary merger (two-to-one tokens); listen to the word boundary. |
| шеффенов | шефинов | Proper-name / foreign-origin pronunciation; check source context and ledger consistency. |

Additional count differences include numeric strings rendered as digits and word-boundary segmentation. The complete canonicalized alignment reports 33 replacements after normalizing dotted initials and joined numerals; there were no pure deletion or insertion spans. The final ten words were recovered contiguously and the final word «одной» was present. This supports the absence of a large truncation, but does not remove the need to review each replacement.

**Rule for later sections:** do not add every ASR difference automatically to the approved spelling list. Only promote an item into the book-wide pronunciation canon after listening and a source/editorial decision. Keep source spelling, pronunciation cue, ASR output and human decision as separate fields.


## 10. Pronunciation and prosody additions — 2026-12-30

| Entry | Canonical form | Rule / note | Status |
|---|---|---|---|
| §3 compound | вкривь-вкось | Preserve both components and the hyphen. The owner heard «вкось» blurred; articulate the second component distinctly, including its soft final consonant. | listener review required |
| §3 stone names | мельничными, жерновыми и почечными камнями | «Мельничными», «жерновыми», «почечными» are coordinated adjectives agreeing with «камнями». Do not substitute noun «жернова́ми». | approved morphology; listen-check |
| §4 Biblical name chain | Адам, Сем, Хам, Иафет | Preserve translator's spelling «Сем»; do not silently modernize to «Сим». Pronounce as four separate names. | preserve-source-form; listen-check |
| §4 names | Авессало́м; Самсо́н; Ио́сиф; Иафе́т | Stress cues for narration in the first portrait paragraph. | pronunciation cues added; listen-check |
| §4 irony cue | «Жаль — не принца, а его прекрасных волос!» | Use a restrained dry ironic aside, not theatrical comedy. | performance note |

Owner prosody feedback (Take5): the overall voice and pace are comfortable/good; improve natural variation of logical pauses and add occasional semantic accents to avoid monotony. Keep light irony where text supports it. This is not a request to slow the whole book. Carry these directions into later sections.
