import tkinter as tk
import json
from storage import carregar_tarefas, salvar_tarefas

tarefas = carregar_tarefas()

def adicionar_tarefa(entry, lista):
    texto = entry.get()
    if texto:
        tarefas.append({"texto": texto, "feito": False})
        salvar_tarefas(tarefas)
        atualizar_lista(lista)
        entry.delete(0, tk.END)

def marcar_feito(index):
    tarefas[index]["feito"] = not tarefas[index]["feito"]
    salvar_tarefas(tarefas)

def atualizar_lista(lista):
    lista.delete(0, tk.END)
    for i, tarefa in enumerate(tarefas):
        texto = tarefa["texto"]
        if tarefa["feito"]:
            texto += " ✔"
        lista.insert(tk.END, texto)

def criar_janela():
    janela = tk.Tk()
    janela.title("To-Do List")

    entry = tk.Entry(janela, width=40)
    entry.pack(padx=10, pady=5)

    lista = tk.Listbox(janela, width=50)
    lista.pack(padx=10, pady=5)

    botao_add = tk.Button(janela, text="Adicionar", command=lambda: adicionar_tarefa(entry, lista))
    botao_add.pack(padx=10, pady=5)

    lista.bind("<Double-1>", lambda e: [marcar_feito(lista.curselection()[0]), atualizar_lista(lista)])

    atualizar_lista(lista)
    janela.mainloop()
