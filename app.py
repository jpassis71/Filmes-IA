from flask import Flask, render_template, request
from filmes import recomendar_filme
from historico import salvar_historico
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    filme = None

    if request.method == "POST":

        genero = request.form["genero"]

        filme = recomendar_filme(genero)

        salvar_historico(genero, filme)

    return render_template("index.html", filme=filme)

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )