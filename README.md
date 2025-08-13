# Projeto de Envio de Mensagens WhatsApp

Este projeto permite enviar mensagens automáticas via WhatsApp usando **Z-API** e buscar contatos de um banco **Supabase**.  

## Funcionalidades

- Consulta contatos no Supabase.
- Checagem de status da instância Z-API.
- Envio de mensagens personalizadas para os contatos.
- Retorno do `messageId` para cada mensagem enviada.

## Pré-requisitos

- Python 3.10+  
- Conta na Z-API com instância configurada.  
- Conta no Supabase com tabela `contatos` contendo os campos `nome` e `telefone`.  

## Instalação

1. Clone o repositório:
```bash
git clone <seu-repo>
cd supabase_zapi
```

2. Crie e ative um ambiente virtual:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. Crie o arquivo .env baseado no .env.example:
```bash
SUPABASE_URL=<sua-supabase-url>
SUPABASE_KEY=<sua-supabase-key>
ZAPI_INSTANCE_ID=<id-da-instancia>
ZAPI_INSTANCE_TOKEN=<token-da-instancia>
ZAPI_CLIENT_TOKEN=<token-do-client>
```

## Estrutura do projeto

```bash
supabase_zapi/
│── src/
│   ├── main.py           # Script principal
│   ├── supabase_client.py # Busca contatos do Supabase
│   └── zapi_client.py     # Envio de mensagens via Z-API
│── .env
│── .env.example
│── requirements.txt
│── README.md
```

## Configuração do Z_API

1. Crie uma instância e copie o INSTANCE_ID e INSTANCE_TOKEN.
2. Gere o CLIENT_TOKEN na seção de tokens.
3. Liberar seu IP (IPv4 ou IPv6) na aba de restrição de chamadas por IP.
4. Certifique-se de que seu WhatsApp está conectado à instância (método /status).

## Uso

1. Execute o script principal:
```bash
python src/main.py
```
2. Fluxo do script:
- Checa o status da instância Z-API.
- Busca até 3 contatos no Supabase.
- Envia mensagens personalizadas para cada contato ("Olá {nome}, tudo bem com você?").
- Mostra no terminal o messageId de cada envio.

## Observações importantes

- Telefones devem ser somente números, sem espaços ou símbolos (Ex: 5511999998888).
- Limite de contatos por execução está definido como 3 (alterar em main.py se desejar).
- Mensagens são enviadas via Z-API; verifique limites e regras da sua conta.
- Armazene o messageId retornado para responder, deletar ou marcar mensagens futuramente.
- Caso receba erro 403, verifique:
    - Se o IP está liberado na Z-API.
    - Se os tokens estão corretos.
    - Se o WhatsApp está conectado à instância.

## Exemplo de envio 
```bash
from zapi_client import enviar_mensagem

enviar_mensagem("5511999998888", "Olá, tudo bem?")
```
retorno esperado:
```bash
Mensagem enviada para 5511999998888 | messageId: D241XXXX732339502B68
```