from eventhub_consumer import read_events
from processor import process_tweet
from supabase_client import save_result
from pathlib import Path


def main():
    print("Sentiment Worker running...")

    for tweet in read_events():
    # for tweet in [{'text': '{"id": "91", "date": "2022-11-30 11:51:51+00:00", "username": "davelucas", "content": "Another #crypto boss dies https://t.co/92q2qkvsuB via @MetroUK", "url": "https://twitter.com/davelucas/status/1597921347094876160", "hashtags": "[\'crypto\']", "ingestion_time": "2025-12-05T17:47:32.320528"}'},{'text': '{"id": "92", "date": "2022-11-30 11:51:50+00:00", "username": "wins4huejayin", "content": "@UnidefTimes #BNB #cryptonews", "url": "https://twitter.com/wins4huejayin/status/1597921341780660224", "hashtags": "[\'BNB\', \'cryptonews\']", "ingestion_time": "2025-12-05T17:47:32.320528"}'} ]:
        print('tweet is : ',tweet)
        result = process_tweet(tweet)
        save_result(result)
        print("Processed:", result)

if __name__ == "__main__":
    main()
