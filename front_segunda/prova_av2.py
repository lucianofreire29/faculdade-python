import tkinter as tk

contas = [("luciano", "123"), ("admin", "1122")]

root = tk.Tk()
root.title("Faculdade Senac CE")
root.geometry("800x500")

# Tela de login
tela_login = tk.Frame(root)
tela_login.pack(pady=30)

tk.Label(tela_login, text="Aluno").pack()
aluno_entry = tk.Entry(tela_login)
aluno_entry.pack()

tk.Label(tela_login, text="Senha").pack()
senha_entry = tk.Entry(tela_login, show="*")
senha_entry.pack()

mensagem_label = tk.Label(tela_login, text="")
mensagem_label.pack()

# Tela principal
tela_principal = tk.Frame(root)

tk.Label(
    tela_principal,
    text="Bem-vindo ao Sistema!!",
    font=("Arial", 22)
).pack(pady=30)


def login():
    aluno = aluno_entry.get()
    senha = senha_entry.get()

    if (aluno, senha) in contas:
        tela_login.pack_forget()
        tela_principal.pack()
    else:
        mensagem_label["text"] = "Aluno não cadastrado!"


tk.Button(tela_login, text="Login", command=login).pack(pady=10)




root.mainloop()