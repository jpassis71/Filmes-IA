import os
from dotenv import load_dotenv
load_dotenv()
import requests
import random


API_KEY = os.getenv("TMDB_API_KEY")

generos = {
    "acao": 28,
    "terror": 27,
    "comedia": 35,
    "romance": 10749
}

def recomendar_filme(genero):

    id_genero = generos.get(genero)

    url = f"https://api.themoviedb.org/3/discover/movie?api_key={API_KEY}&with_genres={id_genero}&language=pt-BR"

    resposta = requests.get(url)

    dados = resposta.json()

    filmes = dados["results"]

    filme = random.choice(filmes)

    return {
    "titulo": filme["title"],
    "descricao": filme["overview"],
    "poster": f"https://image.tmdb.org/t/p/w500{filme['poster_path']}",
    "nota": filme["vote_average"],
    "lancamento": filme["release_date"]
}