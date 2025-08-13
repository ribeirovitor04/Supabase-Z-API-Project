import os
from supabase import create_client
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not (SUPABASE_URL and SUPABASE_KEY):
    raise ValueError("Supabase não configurada no .env")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def buscar_contatos():
    try:
        resp = supabase.table("contatos").select("*").execute()
        return resp.data or []
    except Exception as e:
        print("Erro ao buscar contatos:", e)
        return []
