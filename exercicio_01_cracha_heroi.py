import tkinter as tk

AVISO = "Preencha todos os campos antes de clicar no botão!"


def gerar_cracha():
    if campo_nome.get() == "" or campo_classe.get() == "":
        resultado.config(text=AVISO, fg="orange")
        return
    nome = campo_nome.get()
    classe = campo_classe.get()
    resultado.config(text=f"Herói: {nome} | Classe: {classe}", fg="black")


janela = tk.Tk()
janela.title("1. Crachá Digital do Herói")
janela.geometry("380x300")

tk.Label(janela, text="Nome do Herói:").pack(pady=(10, 0))
campo_nome = tk.Entry(janela, width=30)
campo_nome.pack()

tk.Label(janela, text="Classe (Mago, Guerreiro, Arqueiro):").pack(pady=(10, 0))
campo_classe = tk.Entry(janela, width=30)
campo_classe.pack()

tk.Button(janela, text="Gerar Crachá", command=gerar_cracha).pack(pady=10)
resultado = tk.Label(janela, text="", wraplength=340, font=("Arial", 11))
resultado.pack(pady=10)

janela.mainloop()
