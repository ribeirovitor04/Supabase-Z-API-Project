import os
import requests
from dotenv import load_dotenv
from supabase_client import buscar_contatos

load_dotenv()

INSTANCE_ID = os.getenv("ZAPI_INSTANCE_ID")
INSTANCE_TOKEN = os.getenv("ZAPI_INSTANCE_TOKEN")
CLIENT_TOKEN = os.getenv("ZAPI_CLIENT_TOKEN")

if not (INSTANCE_ID and INSTANCE_TOKEN and CLIENT_TOKEN):
    raise ValueError("Z-API não configurada no .env")

BASE_URL = f"https://api.z-api.io/instances/{INSTANCE_ID}/token/{INSTANCE_TOKEN}/send-text"

def checar_status():
    try:
        url = f"https://api.z-api.io/instances/{INSTANCE_ID}/token/{INSTANCE_TOKEN}/status"
        r = requests.get(url, headers={"Client-Token": CLIENT_TOKEN})
        r.raise_for_status()
        data = r.json()
        return data.get("connected") and data.get("smartphoneConnected")
    except:
        return False

def enviar_mensagem(numero, mensagem):
    numero = ''.join(filter(str.isdigit, numero))
    payload = {"phone": numero, "message": mensagem}
    try:
        r = requests.post(BASE_URL, headers={"Client-Token": CLIENT_TOKEN}, json=payload)
        data = r.json() if r.text else {}
        if r.status_code == 200:
            msg_id = data.get("messageId") or data.get("id")
            print(f"Mensagem enviada para {numero} | messageId: {msg_id}")
            return msg_id
        print(f"Falha ao enviar para {numero}: {data.get('message')}")
    except Exception as e:
        print(f"Erro ao enviar para {numero}: {e}")
    return None

def main():
    print("Iniciando envio de mensagens...")

    if not checar_status():
        print("Instância não conectada. Corrija IP ou WhatsApp.")
        return

    contatos = buscar_contatos()
    if not contatos:
        print("Nenhum contato encontrado.")
        return

    for c in contatos[:3]:
        nome, telefone = c.get("nome"), c.get("telefone")
        if nome and telefone:
            enviar_mensagem(telefone, f"Olá {nome}, tudo bem com você?")
        else:
            print("Contato inválido:", c)

    print("Processo finalizado.")

if __name__ == "__main__":
    main()
