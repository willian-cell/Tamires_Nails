from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Cria o banco se não existir
def init_db():
    with sqlite3.connect('agendamentos.db') as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS agendamentos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT,
                telefone TEXT,
                email TEXT,
                servico TEXT,
                data TEXT,
                horario TEXT
            )
        ''')

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        nome = request.form["nome"]
        telefone = request.form["telefone"]
        email = request.form["email"]
        servico = request.form["servico"]
        data = request.form["data"]
        horario = request.form["horario"]

        with sqlite3.connect("agendamentos.db") as conn:
            conn.execute("INSERT INTO agendamentos (nome, telefone, email, servico, data, horario) VALUES (?, ?, ?, ?, ?, ?)",
                         (nome, telefone, email, servico, data, horario))

        return redirect("/")

    return render_template("index.html")

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
