import tkinter as tk
from tkinter import messagebox
import numpy as np


nomes = []
notas = []

def adicionar_aluno():
    nome = entry_nome.get()
    try:
        nota = float(entry_nota.get())
    except ValueError:
        messagebox.showerror("Erro", "Digite uma nota válida (número).")
        return

    if nome == "":
        messagebox.showerror("Erro", "Digite o nome do aluno.")
        return

    nomes.append(nome)
    notas.append(nota)

    entry_nome.delete(0, tk.END)
    entry_nota.delete(0, tk.END)

    messagebox.showinfo("Sucesso", f"Aluno {nome} com nota {nota} adicionado!")

def mostrar_maior():
    if not notas:
        messagebox.showwarning("Aviso", "Nenhum aluno cadastrado ainda.")
        return

    max_nota = max(notas)
    idx = notas.index(max_nota)
    messagebox.showinfo("Maior Nota", f"O aluno com maior nota é {nomes[idx]} ({max_nota:.2f})")

def mostrar_media():
    if not notas:
        messagebox.showwarning("Aviso", "Nenhum aluno cadastrado ainda.")
        return

    media = np.average(notas)
    messagebox.showinfo("Média da Turma", f"A média da turma é {media:.2f}")

def mostrar_ranking():
    if not notas:
        messagebox.showwarning("Aviso", "Nenhum aluno cadastrado ainda.")
        return

    # junta nomes e notas, ordena pelo valor da nota (decrescente)
    ranking = sorted(zip(nomes, notas), key=lambda x: x[1], reverse=True)

    # cria string formatada para exibir
    ranking_texto = "\n".join([f"{i+1}º - {aluno}: {nota:.2f}" for i, (aluno, nota) in enumerate(ranking)])

    messagebox.showinfo("Ranking da Turma", ranking_texto)

# janela principal
root = tk.Tk()
root.title("Sistema de Notas")
root.geometry("400x300")

# labels e entradas
tk.Label(root, text="Nome do aluno:").pack(pady=5)
entry_nome = tk.Entry(root, width=30)
entry_nome.pack()

tk.Label(root, text="Nota do aluno:").pack(pady=5)
entry_nota = tk.Entry(root, width=30)
entry_nota.pack()

# botões
tk.Button(root, text="Adicionar Aluno", command=adicionar_aluno).pack(pady=5)
tk.Button(root, text="Mostrar Maior Nota", command=mostrar_maior).pack(pady=5)
tk.Button(root, text="Mostrar Média da Turma", command=mostrar_media).pack(pady=5)
tk.Button(root, text="Mostrar Ranking", command=mostrar_ranking).pack(pady=5)

root.mainloop()

