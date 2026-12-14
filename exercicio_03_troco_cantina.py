import tkinter as tk

AVISO = "Preencha todos os campos antes de clicar no botão!"


def calcular_troco():
    if campo_dinheiro.get() == "" or campo_preco.get() == "":
        resultado.config(text=AVISO, fg="orange")
        return
    try:
        dinheiro = float(campo_dinheiro.get())
        preco = float(campo_preco.get())
    except ValueError:
        resultado.config(text="Digite números válidos (use ponto: 10.50)!", fg="red")
        return
    troco = dinheiro - preco
    resultado.config(text=f"Troco: R$ {troco:.2f}", fg="black")


janela = tk.Tk()
janela.title("3. Troco da Cantina")
janela.geometry("380x300")

tk.Label(janela, text="Dinheiro entregue (use ponto: 10.50):").pack(pady=(10, 0))
campo_dinheiro = tk.Entry(janela, width=30)
campo_dinheiro.pack()

tk.Label(janela, text="Preço do lanche (use ponto: 7.25):").pack(pady=(10, 0))
campo_preco = tk.Entry(janela, width=30)
campo_preco.pack()

tk.Button(janela, text="Calcular Troco", command=calcular_troco).pack(pady=10)
resultado = tk.Label(janela, text="", wraplength=340, font=("Arial", 11))
resultado.pack(pady=10)

janela.mainloop()
