import tkinter as tk

AVISO = "Preencha todos os campos antes de clicar no botão!"


def ver_resultado():
    if campo_nota1.get() == "" or campo_nota2.get() == "":
        resultado.config(text=AVISO, fg="orange")
        return
    try:
        nota1 = float(campo_nota1.get())
        nota2 = float(campo_nota2.get())
    except ValueError:
        resultado.config(text="Digite notas válidas (use ponto: 7.5)!", fg="red")
        return
    media = (nota1 + nota2) / 2
    if media >= 7.0:
        status, cor = "Aprovado", "green"
    elif media >= 5.0:
        status, cor = "Recuperação", "orange"
    else:
        status, cor = "Reprovado", "red"
    resultado.config(text=f"Média: {media:.1f} - {status}", fg=cor)


janela = tk.Tk()
janela.title("8. Boletim Escolar")
janela.geometry("380x300")

tk.Label(janela, text="Nota 1:").pack(pady=(10, 0))
campo_nota1 = tk.Entry(janela, width=30)
campo_nota1.pack()

tk.Label(janela, text="Nota 2:").pack(pady=(10, 0))
campo_nota2 = tk.Entry(janela, width=30)
campo_nota2.pack()

tk.Button(janela, text="Ver Resultado", command=ver_resultado).pack(pady=10)
resultado = tk.Label(janela, text="", wraplength=340, font=("Arial", 11))
resultado.pack(pady=10)

janela.mainloop()
