# Sentiment Processor

This project analyzes the sentiment of tweets related to Bitcoin and stores the results in a Supabase database. It consumes tweets from an Azure Event Hub, processes them using AI models (either Google Gemini or OpenRouter's free models), and saves the sentiment scores.

## Environment Variables

Create a `.env` file in the `src` directory with the following variables:

```env
# Google Gemini API Key (required if using Gemini for sentiment analysis)
GEMINI_API_KEY=your_gemini_api_key_here

# Azure Event Hub Connection String and Name
EH_CONNECTION_STRING=your_event_hub_connection_string_here
EH_NAME=your_event_hub_name_here

# Supabase Configuration
SUPABASE_URL=your_supabase_project_url_here
SUPABASE_KEY=your_supabase_anon_key_here

# OpenRouter API Key (required if using OpenRouter for sentiment analysis)
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

### Variable Details:

- **GEMINI_API_KEY**: Your Google Gemini API key for using Google's AI models for sentiment analysis. Get one from [Google AI Studio](https://aistudio.google.com/).
- **EH_CONNECTION_STRING**: The connection string for your Azure Event Hub namespace.
- **EH_NAME**: The name of your specific Event Hub within the namespace.
- **SUPABASE_URL**: Your Supabase project URL (e.g., `https://your-project.supabase.co`).
- **SUPABASE_KEY**: Your Supabase anon key (public API key).
- **OPENROUTER_API_KEY**: Your OpenRouter API key for using their free AI models. Get one from [OpenRouter](https://openrouter.ai/).

## How to Set Up

1. Create a `.env` file in the `src` directory using the template above
2. Install dependencies: `pip install -r requirements.txt`
3. Run the application: `python src/main.py`

## Project Structure

- `main.py`: Entry point of the application
- `eventhub_consumer.py`: Connects to Azure Event Hub to consume tweets
- `processor.py`: Processes tweets and analyzes sentiment
- `gemini_client.py`: Uses Google Gemini for sentiment analysis
- `open_router_client.py`: Uses OpenRouter's free models for sentiment analysis
- `supabase_client.py`: Saves sentiment results to Supabase
- `config.py`: Loads environment variables
- `utils.py`: Utility functions for text cleaning

The application will consume tweets from the Event Hub, analyze their sentiment, and store the results in the Supabase database.