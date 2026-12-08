
import tkinter as tk
from tkinter import ttk, messagebox


def resolver_sistema():
    try:
        n = int(quantidade.get())

        A = []
        B = []

        for i in range(n):
            linha = []

            for j in range(n):
                valor = float(campos[i][j].get())
                linha.append(valor)

            A.append(linha)
            B.append(float(resultados[i].get()))

        # Método de Gauss
        for i in range(n):
            pivo = A[i][i]

            if pivo == 0:
                raise ValueError("Sistema não determinado.")

            for j in range(n):
                A[i][j] /= pivo

            B[i] /= pivo

            for k in range(n):
                if k != i:
                    fator = A[k][i]

                    for j in range(n):
                        A[k][j] -= fator * A[i][j]

                    B[k] -= fator * B[i]

        texto = ""

        letras = ["X", "Y", "Z"]

        for i in range(n):
            texto += f"{letras[i]} = {B[i]:.4f}\n"

        resultado.config(text=texto)

    except (ValueError, tk.TclError):
        messagebox.showerror(
            "Erro",
            "Informe valores válidos para todos os campos."
        )


def criar_campos(*args):
    global campos, resultados

    for widget in area_campos.winfo_children():
        widget.destroy()

    n = int(quantidade.get())

    campos = []
    resultados = []

    letras = ["X", "Y", "Z"]

    for i in range(n):
        linha = []

        for j in range(n):
            entrada = tk.Entry(area_campos, width=7)
            entrada.grid(row=i, column=j * 2, padx=4, pady=8)
            entrada.insert(0, "1" if i == j else "0")

            tk.Label(
                area_campos,
                text=letras[j]
            ).grid(row=i, column=j * 2 + 1)

            linha.append(entrada)

            if j < n - 1:
                tk.Label(
                    area_campos,
                    text="+"
                ).grid(row=i, column=j * 2 + 2)

        tk.Label(
            area_campos,
            text="="
        ).grid(row=i, column=n * 2)

        entrada_resultado = tk.Entry(area_campos, width=7)
        entrada_resultado.grid(
            row=i, column=n * 2 + 1, padx=5
        )
        entrada_resultado.insert(0, "0")

        campos.append(linha)
        resultados.append(entrada_resultado)

    resultado.config(text="")


# Janela principal
janela = tk.Tk()
janela.title("Resolvedor de Sistemas Lineares")
janela.geometry("480x350")
janela.resizable(False, False)

tk.Label(
    janela,
    text="RESOLVEDOR DE SISTEMAS LINEARES",
    font=("Arial", 14, "bold")
).pack(pady=15)

tk.Label(
    janela,
    text="Escolha o tamanho do sistema:"
).pack()

quantidade = tk.StringVar(value="2")

selecao = ttk.Combobox(
    janela,
    textvariable=quantidade,
    values=["2", "3"],
    state="readonly",
    width=10
)
selecao.pack(pady=8)
selecao.bind("<<ComboboxSelected>>", criar_campos)

area_campos = tk.Frame(janela)
area_campos.pack(pady=15)

campos = []
resultados = []

tk.Button(
    janela,
    text="Resolver sistema",
    command=resolver_sistema,
    bg="#2459c4",
    fg="white",
    font=("Arial", 11, "bold")
).pack(pady=10)

resultado = tk.Label(
    janela,
    text="",
    font=("Arial", 12),
    justify="left"
)
resultado.pack(pady=10)

criar_campos()

janela.mainloop()
