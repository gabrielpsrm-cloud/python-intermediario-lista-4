import tkinter as tk

AVISO = "Preencha todos os campos antes de clicar no botão!"

ouro = 50


def comprar():
    global ouro
    if campo_item.get() == "" or campo_preco.get() == "":
        resultado.config(text=AVISO, fg="orange")
        return
    try:
        preco = int(campo_preco.get())
    except ValueError:
        resultado.config(text="O preço deve ser um número inteiro!", fg="red")
        return
    item = campo_item.get()
    if ouro >= preco:
        ouro = ouro - preco
        resultado.config(text=f"Você comprou {item}! Ouro restante: {ouro}", fg="green")
    else:
        resultado.config(text=f"Ouro insuficiente para comprar {item}!", fg="red")


janela = tk.Tk()
janela.title("9. Loja da Taverna")
janela.geometry("380x320")

tk.Label(janela, text="Você começa com 50 de ouro.").pack(pady=(10, 0))

tk.Label(janela, text="Nome do Item:").pack(pady=(10, 0))
campo_item = tk.Entry(janela, width=30)
campo_item.pack()

tk.Label(janela, text="Preço do Item (número inteiro):").pack(pady=(10, 0))
campo_preco = tk.Entry(janela, width=30)
campo_preco.pack()

tk.Button(janela, text="Comprar", command=comprar).pack(pady=10)
resultado = tk.Label(janela, text="", wraplength=340, font=("Arial", 11))
resultado.pack(pady=10)

janela.mainloop()
