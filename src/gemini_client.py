import google.generativeai as genai
import os



api_key = os.getenv("GEMINI_API_KEY")
print(f"API Key loaded: {api_key[:10]}..." if api_key else "API Key: None")

# Configure the API key
genai.configure(api_key=api_key)


# Use a supported model
model = genai.GenerativeModel('gemini-2.5-flash-lite')


def analyze_sentiment(text):
    prompt = f"""Analyze Bitcoin sentiment: return a float between -1 (Bitcoin going down) and 1 (Bitcoin going up). Return 0 if not about Bitcoin.

    Tweet: "{text}"

    Return ONLY the number."""    
    response = model.generate_content(prompt)
    return float(response.text.strip())