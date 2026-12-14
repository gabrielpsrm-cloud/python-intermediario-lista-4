import tkinter as tk

AVISO = "Preencha todos os campos antes de clicar no botão!"

fila = []


def entrar_na_fila():
    if campo_nome.get() == "":
        resultado.config(text=AVISO, fg="orange")
        return
    nome = campo_nome.get()
    fila.append(nome)
    campo_nome.delete(0, tk.END)
    nomes = ", ".join(fila)
    resultado.config(
        text=f"Total na fila: {len(fila)}\nNa fila: {nomes}", fg="black"
    )


janela = tk.Tk()
janela.title("10. Fila da Cantina Visual")
janela.geometry("380x300")

tk.Label(janela, text="Nome do Aluno:").pack(pady=(10, 0))
campo_nome = tk.Entry(janela, width=30)
campo_nome.pack()

tk.Button(janela, text="Entrar na Fila", command=entrar_na_fila).pack(pady=10)
resultado = tk.Label(janela, text="", wraplength=340, font=("Arial", 11))
resultado.pack(pady=10)

janela.mainloop()
