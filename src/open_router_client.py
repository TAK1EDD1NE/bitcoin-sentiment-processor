import requests
from config import OPENROUTER_API_KEY 
# OpenRouter API configuration
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
print(OPENROUTER_API_KEY)
# Models in order of preference (best to worst)
MODELS = [
    "amazon/nova-lite-v1",  # Fast and direct
    "google/gemini-2.0-flash-exp:free",
    "nvidia/nemotron-nano-9b-v2:free",
    "meta-llama/llama-3.3-70b-instruct:free",
    "google/gemma-3-27b-it:free",
    "nousresearch/hermes-3-llama-3.1-405b:free",
]

def analyze_sentiment(text):
    """
    Analyze Bitcoin sentiment using OpenRouter models with fallback.
    Returns: float between -1 (Bitcoin going down) and 1 (Bitcoin going up)
    """
    
    prompt = f"""Analyze the sentiment of this tweet about Bitcoin's price direction.

Tweet: "{text}"

Rules:
1. Return a decimal number between -1.0 and 1.0
2. -1.0 = very bearish (Bitcoin price going down)
3. 0.0 = neutral or not about Bitcoin
4. 1.0 = very bullish (Bitcoin price going up)
5. Use decimals like 0.7, -0.3, 0.5 for nuanced sentiment
6. Return ONLY the number, no explanation

Examples:
- "Bitcoin to the moon! 🚀" → 0.9
- "BTC might go up" → 0.4
- "Uncertain about Bitcoin" → 0.0
- "BTC dipping a bit" → -0.3
- "Bitcoin crash incoming!" → -0.9

Return ONLY the number, nothing else."""

    # Try each model one by one
    for i, model in enumerate(MODELS):
        try:
            print(f"Trying model {i+1}/{len(MODELS)}: {model}")
            
            response = requests.post(
                OPENROUTER_URL,
                headers={
                    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                    "Content-Type": "application/json",
                    "HTTP-Referer": "https://your-app.com",  # Optional: your site URL
                    "X-Title": "Bitcoin Sentiment Analyzer"   # Optional: your app name
                },
                json={
                    "model": model,
                    "messages": [
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    "max_tokens": 20,
                    "temperature": 0.3
                },
                timeout=60
            )
            
            # Check if request was successful
            if response.status_code == 200:
                result = response.json()
                print("Response:", result)
                # Extract the score
                content = result['choices'][0]['message']['content'].strip()
                
                # Parse the number (handle various formats)
                score = float(content.replace(',', '.'))
                
                # Clamp to [-1, 1]
                score = max(-1.0, min(1.0, score))
                
                print(f"✓ Success with model {i+1}: score = {score}")
                return score
                
            elif response.status_code == 429:
                # Rate limit hit
                print(f"✗ Model {i+1} rate limited (429)")
                
            elif response.status_code == 402:
                # Insufficient credits
                print(f"✗ Model {i+1} insufficient credits (402)")
                
            else:
                # Other error
                print(f"✗ Model {i+1} failed: {response.status_code} - {response.text}")
            
        except ValueError as e:
            print(f"✗ Model {i+1} returned invalid number: {e}")
            
        except Exception as e:
            print(f"✗ Model {i+1} error: {str(e)}")
        
        # If this was the last model, return 0
        if i == len(MODELS) - 1:
            print("❌ All models failed, returning 0")
            return 0.0
        
        # Wait before trying next model (be nice to API)
        # print(f"Waiting 2 seconds before trying next model...")
        # time.sleep(2)
    
    return 0.0


# # Test function
# if __name__ == "__main__":
#     test_tweets = [{'text': '{"id": "91", "date": "2022-11-30 11:51:51+00:00", "username": "davelucas", "content": "Another #crypto boss dies https://t.co/92q2qkvsuB via @MetroUK", "url": "https://twitter.com/davelucas/status/1597921347094876160", "hashtags": "[\'crypto\']", "ingestion_time": "2025-12-05T17:47:32.320528"}'},{'text': 'Another #crypto boss dies'} ,{'text': 'btc going is getting higher everyday'} ]
    
#     for tweet in test_tweets:
#         print(f"\nTweet: {tweet}")
#         sentiment = analyze_sentiment(tweet)
#         print(f"Sentiment: {sentiment}\n" + "="*50)