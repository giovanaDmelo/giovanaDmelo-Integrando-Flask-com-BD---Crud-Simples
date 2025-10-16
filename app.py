from flask import Flask, jsonify, request
import sqlite3

app = Flask(__name__)

def conectar():
    return sqlite3.connect('banco.db')

def criar_tabela():
    con = conectar()
    cur = con.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS alunos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            idade INTEGER
        )
    ''')
    con.commit()
    con.close()

criar_tabela()

@app.route('/')
def home():
    return 'API de Alunos funcionando!'

@app.route('/alunos', methods=['GET'])
def listar():
    con = conectar()
    cur = con.cursor()
    cur.execute('SELECT * FROM alunos')
    dados = cur.fetchall()
    con.close()
    alunos = [{"id": a[0], "nome": a[1], "idade": a[2]} for a in dados]
    return jsonify(alunos)

@app.route('/alunos', methods=['POST'])
def adicionar():
    novo = request.get_json()
    nome = novo.get('nome')
    idade = novo.get('idade')

    con = conectar()
    cur = con.cursor()
    cur.execute('INSERT INTO alunos (nome, idade) VALUES (?, ?)', (nome, idade))
    con.commit()
    con.close()
    return jsonify({"mensagem": "Aluno adicionado com sucesso!"})

if __name__ == '__main__':
    app.run(debug=True)
