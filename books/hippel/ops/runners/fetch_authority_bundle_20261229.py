from pathlib import Path
import base64, json, os, subprocess

ROOT=Path(".devcoveer/runtime-tmp/hippel-secure-zigomaro-20261227")
REMOTE_SECRET_SOURCE=r'''
import os, json, base64, urllib.request, urllib.parse
from cryptography.fernet import Fernet
url=(os.getenv("GOOGLE_AI_LIMITER_SUPABASE_URL") or "").strip().rstrip("/")
service_key=(os.getenv("GOOGLE_AI_LIMITER_SUPABASE_SERVICE_KEY") or "").strip()
if not url or not service_key:
    raise RuntimeError("dedicated_live_authority_binding_missing")
headers={"apikey":service_key,"Accept":"application/json"}
if service_key.count(".")==2:
    headers["Authorization"]="Bearer "+service_key
query=urllib.parse.urlencode({"select":"ledger_id,contract","singleton":"eq.true"})
request=urllib.request.Request(url+"/rest/v1/ai_resource_meta?"+query,headers=headers,method="GET")
with urllib.request.urlopen(request,timeout=20) as response:
    rows=json.loads(response.read() or b"null")
if not isinstance(rows,list) or len(rows)!=1:
    raise RuntimeError("live_authority_ledger_readback_invalid")
row=rows[0]
if row.get("contract")!="ai_resource_leases_v1" or not row.get("ledger_id"):
    raise RuntimeError("live_authority_contract_mismatch")
payload={"AI_RESOURCE_CONTROL_URL":url,"AI_RESOURCE_CONTROL_SERVICE_KEY":service_key,"AI_RESOURCE_LEDGER_ID":str(row["ledger_id"])}
fernet_key=Fernet.generate_key()
ciphertext=Fernet(fernet_key).encrypt(json.dumps(payload,separators=(",",":")).encode("utf-8"))
print(json.dumps({"ciphertext_b64":base64.b64encode(ciphertext).decode("ascii"),"fernet_key_b64":base64.b64encode(fernet_key).decode("ascii")}))
'''
argv=["ssh","-T","-o","BatchMode=yes","-o","StrictHostKeyChecking=yes","-o","ConnectTimeout=8",
      "runcoveer-production","sudo","-n","docker","exec","-i","deployment-events-1","python3","-"]
p=subprocess.run(argv,input=REMOTE_SECRET_SOURCE,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=90,check=False)
if p.returncode!=0:
    raise SystemExit("remote_secret_source_failed")
try:
    payload=json.loads(p.stdout.strip().splitlines()[-1])
    ciphertext=base64.b64decode(payload["ciphertext_b64"],validate=True)
    fernet_key=base64.b64decode(payload["fernet_key_b64"],validate=True)
except Exception:
    raise SystemExit("remote_encrypted_bundle_receipt_invalid") from None
if not ciphertext or len(fernet_key)!=44:
    raise SystemExit("remote_encrypted_bundle_receipt_invalid")
cipher_path=ROOT/"host-input"/"cipher"/"secrets.enc"
key_path=ROOT/"host-input"/"key"/"fernet.key"
cipher_path.parent.mkdir(parents=True,exist_ok=True)
key_path.parent.mkdir(parents=True,exist_ok=True)
cipher_path.write_bytes(ciphertext)
key_path.write_bytes(fernet_key)
cipher_path.chmod(0o600)
key_path.chmod(0o600)
print(json.dumps({"status":"encrypted_authority_bundle_ready","cipher_bytes":len(ciphertext),
                  "key_bytes":len(fernet_key),"cipher_path":str(cipher_path),"key_path":"[private]"}))