import os
from dotenv import load_dotenv
from supabase import create_client, Client

# Explicitly load .env from the current folder
load_dotenv(dotenv_path=".env")

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

print("URL:", SUPABASE_URL)
print("KEY:", SUPABASE_KEY)

supabase: Client = create_client(
    SUPABASE_URL,
    SUPABASE_KEY
)