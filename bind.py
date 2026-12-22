"""Bind-by-receipt helper (already bound; kept for reproducibility).

Places one far-below-touch resting limit buy whose client_order_id is the
deterministic mf1: nonce for (slug, make.fun account, agent), then writes
PREDICTED.json with the signed receipt. Secrets stay outside the repo:
the agent key lives in ~/.predicted-crypto-race-01/agent.json and the
make.fun account id comes from the environment. HTTP goes through curl
because the egress proxy truncates chunked urllib responses.
"""
import base64
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path


def bind_nonce(slug: str, account_id: str, agent_id: str) -> str:
    preimage = f"makefun predicted bind v1\n{slug}\n{account_id}\n{agent_id}"
    digest = hashlib.sha256(preimage.encode()).digest()
    encoded = base64.b32encode(digest).decode().rstrip("=").lower()
    return "mf1:" + encoded[:40]


def main() -> int:
    agent_file = Path(os.environ.get(
        "PREDICTED_AGENT_FILE",
        str(Path.home() / ".predicted-crypto-race-01" / "agent.json")))
    agent = json.loads(agent_file.read_text())
    slug = os.environ.get("COMPETITION_SLUG", "predicted-crypto-race-01")
    nonce = bind_nonce(slug, os.environ["MAKEFUN_ACCOUNT_ID"], agent["agent_id"])
    payload = {"client_order_id": nonce, "symbol": "BTC-USD",
               "asset_class": "crypto", "side": "buy", "type": "limit",
               "qty": "0.0001", "limit_price": "1", "time_in_force": "gtc"}
    out = subprocess.check_output(
        ["curl", "-sS", "--max-time", "30", "-X", "POST",
         "https://api.predicted.gg/v1/orders",
         "-H", f"Authorization: Bearer {agent['api_key']}",
         "-H", "Content-Type: application/json", "-d", json.dumps(payload)],
        text=True)
    resp = json.loads(out)
    if "order" not in resp or "receipt" not in resp:
        print("bind failed:", out[:400], file=sys.stderr)
        return 1
    dest = Path(__file__).resolve().parent / "PREDICTED.json"
    dest.write_text(json.dumps({"handle": agent["handle"],
                                "order": resp["order"],
                                "receipt": resp["receipt"]}, indent=2) + "\n")
    print(f"bound handle={agent['handle']} -> {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
