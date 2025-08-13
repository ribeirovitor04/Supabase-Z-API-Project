import os
import requests
from dotenv import load_dotenv

load_dotenv()

INSTANCE_ID = os.getenv("ZAPI_INSTANCE_ID")
INSTANCE_TOKEN = os.getenv("ZAPI_INSTANCE_TOKEN")
CLIENT_TOKEN = os.getenv("ZAPI_CLIENT_TOKEN")

if not (INSTANCE_ID and INSTANCE_TOKEN and CLIENT_TOKEN):
    raise ValueError("Z-API não configurada no .env")

BASE_URL = f"https://api.z-api.io/instances/{INSTANCE_ID}/token/{INSTANCE_TOKEN}/send-text"

def enviar_mensagem(numero: str, mensagem: str) -> str | None:
    numero = ''.join(filter(str.isdigit, numero))
    payload = {"phone": numero, "message": mensagem}
    headers = {"Content-Type": "application/json", "Client-Token": CLIENT_TOKEN}

    try:
        r = requests.post(BASE_URL, headers=headers, json=payload)
        data = r.json() if r.text else {}

        if r.status_code == 200:
            msg_id = data.get("messageId") or data.get("id")
            if msg_id:
                print(f"Mensagem enviada para {numero} | messageId: {msg_id}")
                return msg_id
            print(f"Falha ao enviar para {numero}: {data.get('message')}")
        else:
            print(f"HTTP {r.status_code} ao enviar para {numero}: {data.get('message')}")

    except Exception as e:
        print(f"Erro ao enviar para {numero}: {e}")

    return None
