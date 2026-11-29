"""Portal academico para a demonstracao de Flask, MySQL e Apache."""
import os
import mysql.connector
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


def conectar_banco():
    """db e o nome do servico na rede do Docker Compose."""
    return mysql.connector.connect(
        host=os.environ["DB_HOST"],
        port=int(os.environ.get("DB_PORT", "3306")),
        database=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        connection_timeout=5,
        charset="utf8mb4",
    )


@app.get("/")
def inicio():
    return render_template("index.html", pagina="inicio")


@app.get("/sobre")
def sobre():
    return render_template("sobre.html", pagina="sobre")


@app.get("/alunos")
def alunos():
    busca = request.args.get("q", "").strip()[:100]
    try:
        with conectar_banco() as conexao:
            with conexao.cursor(dictionary=True) as cursor:
                if busca:
                    cursor.execute(
                        "SELECT id, nome, curso FROM alunos "
                        "WHERE nome LIKE %s ORDER BY id", (f"%{busca}%",)
                    )
                else:
                    cursor.execute("SELECT id, nome, curso FROM alunos ORDER BY id")
                registros = cursor.fetchall()
    except mysql.connector.Error:
        app.logger.exception("Nao foi possivel consultar o banco")
        return render_template(
            "alunos.html", pagina="alunos", alunos=[], busca=busca, erro=True
        ), 503
    return render_template(
        "alunos.html", pagina="alunos", alunos=registros, busca=busca, erro=False
    )


@app.get("/health")
def health():
    try:
        with conectar_banco() as conexao:
            with conexao.cursor() as cursor:
                cursor.execute("SELECT 1")
                cursor.fetchone()
        return jsonify(status="ok", banco="conectado")
    except mysql.connector.Error:
        app.logger.exception("Banco indisponivel na verificacao de saude")
        return jsonify(status="erro", banco="indisponivel"), 503


if __name__ == "__main__":
    # Servidor de desenvolvimento para este laboratorio academico.
    app.run(host="0.0.0.0", port=5000, debug=False)
