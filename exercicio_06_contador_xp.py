import tkinter as tk

pontos = 0


def somar():
    global pontos
    pontos += 1
    placar.config(text=f"Pontos de XP: {pontos}")


def diminuir():
    global pontos
    pontos -= 1
    placar.config(text=f"Pontos de XP: {pontos}")


janela = tk.Tk()
janela.title("6. Contador de XP")
janela.geometry("300x220")

placar = tk.Label(janela, text="Pontos de XP: 0", font=("Arial", 16))
placar.pack(pady=20)

tk.Button(janela, text="+", width=6, command=somar).pack(pady=5)
tk.Button(janela, text="-", width=6, command=diminuir).pack(pady=5)

janela.mainloop()
