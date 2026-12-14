import tkinter as tk

AVISO = "Preencha todos os campos antes de clicar no botão!"


def dobrar():
    if campo_moedas.get() == "":
        resultado.config(text=AVISO, fg="orange")
        return
    try:
        moedas = int(campo_moedas.get())
    except ValueError:
        resultado.config(text="Digite um número inteiro válido!", fg="red")
        return
    total = moedas * 2
    resultado.config(text=f"Você agora tem {total} moedas!", fg="black")


janela = tk.Tk()
janela.title("2. Dobrador de Moedas")
janela.geometry("380x260")

tk.Label(janela, text="Quantas moedas de ouro você tem?").pack(pady=(10, 0))
campo_moedas = tk.Entry(janela, width=30)
campo_moedas.pack()

tk.Button(janela, text="Dobrar Tesouro", command=dobrar).pack(pady=10)
resultado = tk.Label(janela, text="", wraplength=340, font=("Arial", 11))
resultado.pack(pady=10)

janela.mainloop()
