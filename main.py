import requests
import json
import time
import os

# Seus dados do Grafana Cloud
LOKI_URL = os.getenv("LOKI_URL")
LOKI_USER = os.getenv("LOKI_USER") 	
LOKI_TOKEN = os.getenv("LOKI_TOKEN")

def enviar_log_diagnostico(metodo, path, headers, body):
    payload = {
        "streams": [
            {
                "stream": {
                    "job": "honeypot-docker",
                    "host": "render-app"
                },
                "values": [
                    [
                        str(time.time_ns()), 
                        json.dumps({
                            "method": metodo,
                            "path": path,
                            "headers": dict(headers),
                            "body": body
                        })
                    ]
                ]
            }
        ]
    }

    # A mágica da Basic Auth acontece aqui:
    response = requests.post(
        LOKI_URL,
        json=payload,
        auth=(LOKI_USER, LOKI_TOKEN) # Requests cuida do Base64 automaticamente
    )
    
    if response.status_code == 204:
        print("Log enviado com sucesso!")
    else:
        print(f"Erro {response.status_code}: {response.text}")

# Exemplo de teste manual
enviar_log_diagnostico("POST", "/login", {"User-Agent": "sqlmap"}, "id=1' OR 1=1")