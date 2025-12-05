from utils import clean_text
from gemini_client import analyze_sentiment
from open_router_client import analyze_sentiment as open_router_analyze_sentiment
def process_tweet(tweet):
    
    # Check if tweet is a dict with 'text' key or just a string
    if isinstance(tweet, dict):
        raw_text = tweet.get('text', '')
        
    else:
        raw_text = tweet
    cleaned = clean_text(raw_text)
    # score = analyze_sentiment(cleaned)
    score = open_router_analyze_sentiment(cleaned)
    return {
        "tweet_text": raw_text,
        "sentiment": score,
    }
