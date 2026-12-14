import tkinter as tk

AVISO = "Preencha todos os campos antes de clicar no botão!"


def calcular():
    if campo_nome.get() == "" or campo_idade.get() == "":
        resultado.config(text=AVISO, fg="orange")
        return
    try:
        idade = int(campo_idade.get())
    except ValueError:
        resultado.config(text="A idade deve ser um número inteiro!", fg="red")
        return
    nome = campo_nome.get()
    dias = idade * 365
    resultado.config(
        text=f"{nome}, você já viveu aproximadamente {dias} dias!", fg="black"
    )


janela = tk.Tk()
janela.title("5. Calculadora de Dias Vividos")
janela.geometry("380x300")

tk.Label(janela, text="Nome:").pack(pady=(10, 0))
campo_nome = tk.Entry(janela, width=30)
campo_nome.pack()

tk.Label(janela, text="Idade (em anos):").pack(pady=(10, 0))
campo_idade = tk.Entry(janela, width=30)
campo_idade.pack()

tk.Button(janela, text="Calcular", command=calcular).pack(pady=10)
resultado = tk.Label(janela, text="", wraplength=340, font=("Arial", 11))
resultado.pack(pady=10)

janela.mainloop()
