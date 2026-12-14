import tkinter as tk

AVISO = "Preencha todos os campos antes de clicar no botão!"


def atacar():
    if campo_ataque.get() == "" or campo_dano.get() == "":
        resultado.config(text=AVISO, fg="orange")
        return
    try:
        dano = int(campo_dano.get())
    except ValueError:
        resultado.config(text="O dano deve ser um número inteiro!", fg="red")
        return
    ataque = campo_ataque.get()
    dano_total = dano * 3
    resultado.config(
        text=f"O golpe {ataque} causou {dano_total} de dano crítico!", fg="black"
    )


janela = tk.Tk()
janela.title("4. Golpe Crítico da Estrela Ninja")
janela.geometry("380x300")

tk.Label(janela, text="Nome do Ataque:").pack(pady=(10, 0))
campo_ataque = tk.Entry(janela, width=30)
campo_ataque.pack()

tk.Label(janela, text="Dano Base (número inteiro):").pack(pady=(10, 0))
campo_dano = tk.Entry(janela, width=30)
campo_dano.pack()

tk.Button(janela, text="Atacar Chefão", command=atacar).pack(pady=10)
resultado = tk.Label(janela, text="", wraplength=340, font=("Arial", 11))
resultado.pack(pady=10)

janela.mainloop()
