from flask import Flask
import random

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<h1>testando</h1>"


@app.route("/secreta")
def secreta():
    frases = [
        "De acordo com um estudo realizado em 2018, mais de 50% das pessoas entre 18 e 34 anos se consideram dependentes de seus smartphones.",
        "O estudo da dependência tecnológica é uma das áreas mais relevantes da pesquisa científica moderna.",
        "Segundo um estudo de 2019, mais de 60% das pessoas respondem a mensagens de trabalho em seus smartphones dentro de 15 minutos após sair do trabalho.",
        "Uma forma de combater a dependência tecnológica é buscar atividades que tragam prazer e melhorem o humor."
    ]
    return f"<h1>{random.choice(frases)}</h1>"

@app.route("/shrek")
def shrek():
    return """
    <h1>Shrek feliz 😄</h1>
    <img src="https://tse2.mm.bing.net/th/id/OIP.IrwkQMjMrmt-Nr9Wuo63twHaLN?cb=defcache2defcache=1&rs=1&pid=ImgDetMain&o=7&rm=3" width="400">
    """

@app.route("/shrekbravo")
def shrek_bravo():
    return """
    <h1>Shrek bravo 😡</h1>
    <img src="https://conteudo.imguol.com.br/c/noticias/40/2018/04/02/shrek-bravo-1522707298151_615x300.jpg" width="400">
    """

@app.route("/shrekaleatorio")
def shrek_aleatorio():
    imagens = [
        "https://conteudo.imguol.com.br/c/noticias/40/2018/04/02/shrek-bravo-1522707298151_615x300.jpg",
        "https://tse2.mm.bing.net/th/id/OIP.IrwkQMjMrmt-Nr9Wuo63twHaLN?cb=defcache2defcache=1&rs=1&pid=ImgDetMain&o=7&rm=3",
        "https://i.redd.it/v5bu1hlcfthb1.png"
    ]
    img = random.choice(imagens)
    return f"""
    <h1>Shrek aleatório 😂</h1>
    <img src="{img}" width="400">
    """

app.run(debug=True)
