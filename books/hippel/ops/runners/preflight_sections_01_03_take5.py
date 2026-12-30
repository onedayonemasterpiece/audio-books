from pathlib import Path
import hashlib, json, re, py_compile

ROOT = Path(".devcoveer/runtime-tmp/hippel-secure-zigomaro-20261227")
source = ROOT / "sections-01-03-stress-marked.txt"
chunk_path = ROOT / "sections-01-03-chunk-map.json"
editorial_path = ROOT / "sections-01-03-editorial-preparation.json"
runner = ROOT / "run_sections_01_03_persistent_live_take5.py"
out = ROOT / "sections-01-03-three-sections-take5-20261230" / "Algenib"
sha = lambda b: hashlib.sha256(b).hexdigest()

assert source.is_file() and chunk_path.is_file() and editorial_path.is_file() and runner.is_file()
assert not out.exists(), "take5_output_must_be_new"
raw = json.loads(chunk_path.read_text(encoding="utf-8"))
ed = json.loads(editorial_path.read_text(encoding="utf-8"))
s = source.read_text(encoding="utf-8")
rows = raw["chunks"]
paragraphs = [p.strip() for p in re.split(r"\n\s*\n", s.strip()) if p.strip()]
assert sha(source.read_bytes()) == "23450ea30af71561f48a8240c0a2d9c9ef5714a4ea802d27cd5cb1209cf93c3f"
assert raw["raw_source_slice_sha256"] == "434d87305a91feb3b5fa8b4f30ad4906980db4604393a0ed1a32d8e2bbbfff02"
assert raw["read_script_sha256"] == sha(source.read_bytes())
assert len(paragraphs) == 24 and len(rows) == 18 and raw["total_words"] == 1350
assert sum(x["words"] for x in rows) == 1350
assert [x["words"] for x in raw["sections"]] == [83,422,845]
seen = {1:[],2:[],3:[]}
for row in rows:
    assert sha(row["text"].encode("utf-8")) == row["source_sha256"]
    assert row["words"] == len(row["text"].split())
    seen[row["section"]].extend(row["paragraph_numbers"])
assert seen == {1:[1],2:[1,2,3,4,5,6,7,8],3:list(range(1,16))}
assert ed["lexical_text_unchanged"] is True

t = runner.read_text(encoding="utf-8")
compile(t, str(runner), "exec")
py_compile.compile(str(runner), doraise=True)
checks = {
    "unique_take5_output": 'sections-01-03-three-sections-take5-20261230' in t,
    "one_guarded_audiobooks_consumer": 'consumer="audiobooks"' in t and "provider_run=shared_provider_run" in t,
    "fixed_algenib": 'VOICE = "Algenib"' in t,
    "one_persistent_live_transport": "shared_provider_run" in t and "run_guarded" in t,
    "immutable_run_snapshot": "run-input-snapshot.json" in t and "chunk-map-frozen.json" in t,
    "submitted_input_receipts": 'record_event("turn_input_submitted"' in t,
    "saved_input_audio_receipts": 'record_event("turn_saved", **saved_receipt)' in t,
    "reconciles_source_and_wav": "run_scoped_input_audio_receipt_mismatch" in t,
    "all_18_turns": 'len(chunk_rows) != 18' in t and "len(submitted_inputs) != len(chunk_rows)" in t,
    "no_time_stretch": '"time_stretch": False' in t,
    "preferred_pace_guidance": "105–112 слов в минуту" in t,
}
assert all(checks.values()), checks
print(json.dumps({
    "status":"preflight_take5_pass",
    "words":1350,"paragraphs":24,"sections":3,"turns":18,
    "chunk_words":[x["words"] for x in rows],
    "read_script_sha256":sha(source.read_bytes()),
    "chunk_map_sha256":sha(chunk_path.read_bytes()),
    "runner_sha256":sha(runner.read_bytes()),
    "checks":checks,
    "output_directory_absent":not out.exists(),
    "provider_call_made":False
},ensure_ascii=False,indent=2))