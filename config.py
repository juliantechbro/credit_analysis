import os
from dotenv import load_dotenv
import sqlite3
from openai import OpenAI

load_dotenv()

# Financial Modeling Prep API key
FMP_API_KEY = os.getenv("FMP_API_KEY")

# Setup OpenAI client
# Get environment variables
# Get environment variables
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    print("🚫 OPENAI_API_KEY is not set in the environment.")

client = OpenAI(api_key=OPENAI_API_KEY)


