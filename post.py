import os, json, random
import tweepy
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# v2 client with user context
client = tweepy.Client(
    consumer_key=os.environ["TW_CONSUMER_KEY"],
    consumer_secret=os.environ["TW_CONSUMER_SECRET"],
    access_token=os.environ["TW_ACCESS_TOKEN"],
    access_token_secret=os.environ["TW_ACCESS_TOKEN_SECRET"]
)

HERE = Path(__file__).resolve().parent
json_path = HERE / "excerpts_full.json"

with open(json_path, "r", encoding="utf-8") as f:
    pool = json.load(f)

entry = random.choice(pool)
quote = entry["quote"].strip()
cite  = entry["cite"].strip()

tweet = f"“{quote}” — Deleuze & Guattari, {cite}"
if len(tweet) > 280:
    tweet = tweet[:277] + "…"

# v2 POST /2/tweets
resp = client.create_tweet(text=tweet)
print("Posted ✅", resp.data)