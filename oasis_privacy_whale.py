import requests, time

def oasis_privacy():
    print("Oasis Network — Privacy Whale Detected (> 500k ROSE in one shielded tx)")
    seen = set()
    while True:
        r = requests.get("https://explorer.sapphire.oasis.io/api/v1/transactions?limit=30")
        for tx in r.json().get("list", []):
            h = tx["hash"]
            if h in seen: continue
            seen.add(h)

            # Shielded (confidential) transfer
            if not tx.get("is_confidential"): continue
            amount = tx.get("amount", 0) / 1e9
            if amount >= 500_000:
                print(f"PRIVACY WHALE MOVED\n"
                      f"{amount:,.0f} ROSE transferred — fully hidden\n"
                      f"Hash: {h}\n"
                      f"Block: {tx['round']}\n"
                      f"https://explorer.sapphire.oasis.io/tx/{h}\n"
                      f"→ No one will ever know from/to addresses\n"
                      f"→ True privacy in action\n"
                      f"{'-'*60}")
        time.sleep(3.8)

if __name__ == "__main__":
    oasis_privacy()
