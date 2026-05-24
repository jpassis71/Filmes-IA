import json
import os
from datetime import datetime
import requests

ARQUIVO = "historico.json"

def salvar_historico(genero, filme):

    historico = []

    if os.path.exists(ARQUIVO):

        with open(ARQUIVO, "r", encoding="utf-8") as f:
            historico = json.load(f)

    historico.append({
        "genero": genero,
        "filme": filme["titulo"],
        "data": datetime.now().strftime("%d/%m/%Y %H:%M")
    })

    with open(ARQUIVO, "w", encoding="utf-8") as f:

        json.dump(
            historico,
            f,
            indent=4,
            ensure_ascii=False
        )

    requests.post(
    "https://jpassis71.app.n8n.cloud/webhook-test/Filmes-IA",
    json={
        "genero": genero,
        "filme": filme["titulo"],
        "data": datetime.now().strftime("%d/%m/%Y %H:%M")
    }
)    