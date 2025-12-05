from dotenv import load_dotenv
import os
print("Current directory:", os.getcwd())


load_dotenv()

GEMINI_API_KEY      = os.getenv("GEMINI_API_KEY")

EH_CONNECTION_STRING = os.getenv("EH_CONNECTION_STRING")
EH_NAME              = os.getenv("EH_NAME")

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")