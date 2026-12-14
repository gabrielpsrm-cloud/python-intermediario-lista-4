import tkinter as tk

AVISO = "Preencha todos os campos antes de clicar no botão!"


def verificar_acesso():
    if campo_nome.get() == "" or campo_idade.get() == "":
        resultado.config(text=AVISO, fg="orange")
        return
    try:
        idade = int(campo_idade.get())
    except ValueError:
        resultado.config(text="A idade deve ser um número inteiro!", fg="red")
        return
    nome = campo_nome.get()
    if idade >= 14:
        resultado.config(text=f"Acesso liberado, {nome}!", fg="green")
    else:
        resultado.config(
            text=f"Acesso negado, {nome}! Idade mínima: 14 anos.", fg="red"
        )


janela = tk.Tk()
janela.title("7. Catraca da Guilda de Robótica")
janela.geometry("380x300")

tk.Label(janela, text="Nome do aluno:").pack(pady=(10, 0))
campo_nome = tk.Entry(janela, width=30)
campo_nome.pack()

tk.Label(janela, text="Idade:").pack(pady=(10, 0))
campo_idade = tk.Entry(janela, width=30)
campo_idade.pack()

tk.Button(janela, text="Verificar Acesso", command=verificar_acesso).pack(pady=10)
resultado = tk.Label(janela, text="", wraplength=340, font=("Arial", 11))
resultado.pack(pady=10)

janela.mainloop()
