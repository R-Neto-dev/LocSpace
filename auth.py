from main import app
from flask import render_template, request, redirect, url_for, flash, session
import json

@app.route("/")
def home():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    if request.method == "POST":
        nome = request.form.get("nome")
        senha = request.form.get("senha")
        
        with open("usuarios.json") as usuariosTemp:
            usuarios = json.load(usuariosTemp)
            cont = 0
            for usuario in usuarios:
                cont += 1
                
                # if nome =="adm" and senha == "000":
                #     return render_template("cadastro.html")
                
                if usuario["nome"] == nome and usuario["senha"] == senha:
                    session.clear()
                    session['usuario_logado'] = nome
                    return redirect("/inicio")
                
                if cont >= len(usuarios):
                    flash("Usuário ou senha inválidos. Tente novamente.")
                    return render_template("login.html")
    return redirect("/")


@app.route("/cadastro")
def tela_cadastro():
    return render_template("cadastro.html")
                
@app.route("/cadastro", methods=["POST"])
def cadastro():
    nome = request.form.get("nome")
    senha = request.form.get("senha")

    user = [
        {
            "nome": nome,
            "senha": senha
        }
    ]

    with open("usuarios.json", "r") as usuariosTemp:
        usuarios = json.load(usuariosTemp)

    usuarioNovo = user + usuarios

    with open("usuarios.json", "w") as gravarTemp:
        json.dump(usuarioNovo, gravarTemp, indent=4)

    flash("Usuário cadastrado com sucesso!")
    return render_template("cadastro.html")