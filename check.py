"""Recompute Bitcoin hashprice for one block from public data: python3 check.py 900000"""
import json, sys, urllib.request

height = int(sys.argv[1])
req = urllib.request.Request(f"https://mempool.space/api/v1/blocks/{height}", headers={"User-Agent": "hashprice-check"})
block = json.load(urllib.request.urlopen(req, timeout=20))[0]
difficulty, reward, fees = block["difficulty"], block["extras"]["reward"], block["extras"]["totalFees"]
ph = difficulty * 2**32 / 600 / 1e15
print(f"block        {block['height']}   {block['id'][:28]}...")
print(f"difficulty   {difficulty:,.0f}")
print(f"reward       {reward:,} sats, of which fees {fees:,}")
print(f"hashrate     {ph:,.0f} PH/s   = difficulty * 2^32 / 600")
print(f"hashprice    {reward * 144 / ph:,.0f} sats/PH/day   = reward * 144 / hashrate")
