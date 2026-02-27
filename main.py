import requests
import json
import time
import os

# Seus dados do Grafana Cloud
LOKI_URL = os.getenv("LOKI_URL")
LOKI_USER = os.getenv("LOKI_USER") 	
LOKI_TOKEN = os.getenv("LOKI_TOKEN")

import os
import time
import requests
import json
from flask import Flask, request

app = Flask(__name__)

# Configurações (Preencha no Render/Docker como Variáveis de Ambiente)
LOKI_URL = "https://logs-prod-024.grafana.net/loki/api/v1/push"
LOKI_USER = os.getenv("LOKI_USER")  # Seu número de 7 dígitos
LOKI_TOKEN = os.getenv("LOKI_TOKEN") # O token glc_... que você gerou

def send_to_grafana(data):
    # O Loki exige um formato específico de 'streams'
    payload = {
        "streams": [
            {
                "stream": {
                    "job": "honeypot-research",
                    "target": "render-app"
                },
                "values": [
                    [str(time.time_ns()), json.dumps(data)]
                ]
            }
        ]
    }
    
    try:
        res = requests.post(
            LOKI_URL, 
            json=payload, 
            auth=(LOKI_USER, LOKI_TOKEN)
        )
        # O Loki retorna 204 se estiver tudo OK
        print(f"Grafana Status: {res.status_code}")
    except Exception as e:
        print(f"Erro ao enviar: {e}")

@app.route('/', defaults={'path': ''}, methods=['GET', 'POST', 'PUT', 'DELETE'])
@app.route('/<path:path>', methods=['GET', 'POST', 'PUT', 'DELETE'])
def logger(path):
    # Captura absoluta de tudo para análise de WAF/SQLMap
    log_entry = {
        "timestamp": time.ctime(),
        "method": request.method,
        "path": f"/{path}",
        "ip": request.headers.get('X-Forwarded-For', request.remote_addr),
        "user_agent": request.headers.get('User-Agent'),
        "headers": dict(request.headers),
        "args": request.args.to_dict(),
        "body": request.get_data(as_text=True)
    }
    
    send_to_grafana(log_entry)
    return "Node captured for analysis.", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)