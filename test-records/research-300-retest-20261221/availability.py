"""Read the configured provider's availability flag only. Never persist balances."""
from datetime import datetime, timezone
import json, httpx
from evaluate import first,HERE

def check():
    client = first.DeepSeekClient.environment()
    try:
        r=httpx.get("https://api.deepseek.com/user/balance",trust_env=False,
                    follow_redirects=False,verify=True,timeout=10,
                    headers={"Authorization":"Bearer "+client._key})
        value=r.json().get("is_available") if r.status_code==200 else None
        result=dict(http=r.status_code,available=value if isinstance(value,bool) else None)
    except Exception as exc:
        result=dict(error=type(exc).__name__,available=None)
    result["utc"]=datetime.now(timezone.utc).isoformat()
    print(result)
    with (HERE/"availability.jsonl").open("a",encoding="utf8") as f:
        f.write(json.dumps(result)+"\n")
    return result["available"]

if __name__=="__main__": check()
