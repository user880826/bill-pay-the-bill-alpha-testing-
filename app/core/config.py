import os
from dotenv import load_dotenv
from supabase import create_client, Client


load_dotenv()

class Settings:

    SUPABASE_URL: str = os.getenv("SUPABASE_URL")
    SUPABASE_ANON_KEY: str = os.getenv("SUPABASE_ANON_KEY")
    SUPABASE_SERVICE_ROLE_KEY: str = os.getenv("SUPABASE_SERVICE_ROLE_KEY")

settings = Settings()


supabase: Client = create_client(settings.SUPABASE_URL, settings.SUPABASE_ANON_KEY)


supabase_admin: Client = create_client(settings.SUPABASE_URL, settings.SUPABASE_SERVICE_ROLE_KEY)