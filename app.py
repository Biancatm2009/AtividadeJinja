from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index1():
 nome_usuario = "Rebecca"
 return render_template("index1.html", usuario= nome_usuario)


@app.route("/numero2")
def index2():
 nome_usuario = "Ana"
 idade_usuario = 7
 return render_template("index2.html", nome = nome_usuario, idade = idade_usuario)
    
    
@app.route("/numero3")    
def index3():
 dadosUsuario = {"nome": "Ana", "email": "ana@email.com"}
 return render_template("index3.html", dados = dadosUsuario)


@app.route("/numero4")    
def index4():
 nomes = ["Bia","Ana", "Manu","Rebecca"]
 return render_template("index4.html", LsNome = nomes)
    
    
@app.route("/numero5")    
def index5():
 nota = 7
 return render_template("index5.html", nota = nota)

    
if __name__ == "__main__":
 app.run(debug= True)
