import json
import os

CAMINHO = "tasks.json"

def carregar_tarefas():
    if not os.path.exists(CAMINHO):
        return []
    with open(CAMINHO, "r", encoding="utf-8") as f:
        return json.load(f)

def salvar_tarefas(tarefas):
    with open(CAMINHO, "w", encoding="utf-8") as f:
        json.dump(tarefas, f, ensure_ascii=False, indent=2)
