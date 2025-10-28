from flask import Flask,render_template, request

import math

app = Flask(__name__)


@app.route('/')
def home():
    return "Hello, World!"

""" Index """
@app.route('/index')
def index():
    titulo = "IEVN-1OO1"
    listado = ["Python", "Flask", "HTML", "CSS", "JavaScript"]
    return render_template('index.html', titulo=titulo, listado=listado)

""" A por B """
@app.route('/aporb')
def aporb():
    return render_template('aporb.html')
""" Resultado """
@app.route("/resultado", methods=["POST"])
def resultado():
    n1=request.form.get("a")
    n2=request.form.get("b")
    return "La mutiplicacion de {} y {} es {}".format(n1,n2,int(n1)*int(n2))

""" Distancias """
@app.route("/distancia/", methods=["POST","GET"])
def distancia():
    x1 = float(request.args.get("x1", 0))
    y1 = float(request.args.get("y1", 0))
    x2 = float(request.args.get("x2", 0))
    y2 = float(request.args.get("y2", 0))

    resultado = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    return render_template("distancia.html", resultado=resultado)
   
    
@app.route("/hola")
def func():
    return "<h1>Hola!</h1>"

@app.route("/user/<string:user>")
def user(user):
    return "<h1>Hello, {}!</h1>".format(user)

@app.route("/square/<int:num>")
def square(num):
    return "<h1>The square of {}.</h1>".format(num,num**2)

@app.route("/repeat/<string:text>/<int:times>")
def repeat(text, times):
    return "<h1>" + " ".join([text]*times) + "</h1>"

@app.route("/suma/<float:a>/<float:b>")
def suma(a, b):
    return "<h1>The sum of {} and {} is {}.</h1>".format(a,b, a + b)

@app.route("/prueba")
def func12():
    return ""

""" FIGURAS """
@app.route("/figuras", methods=['GET', 'POST'])
def figuras():
    resultado = ""

    if request.method == 'POST':
        figura = request.form.get('figura')

        def to_float(valor):
            try:
                return float(valor)
            except (TypeError, ValueError):
                return 0

        if figura == 'circulo':
            radio = to_float(request.form.get('radio'))
            area = math.pi * radio**2
            resultado = "Área del círculo es: {}".format(round(area, 2))

        elif figura == 'rectangulo':
            base = to_float(request.form.get('base'))
            altura = to_float(request.form.get('altura'))
            area = base * altura
            resultado = "Área del rectángulo es: {}".format(round(area, 2))

        elif figura == 'triangulo':
            baseT = to_float(request.form.get('baseT'))
            alturaT = to_float(request.form.get('alturaT'))
            area = (baseT * alturaT) / 2
            resultado = "Área del triángulo es: {}".format(round(area, 2))

        elif figura == 'pentagono':
            lado = to_float(request.form.get('lado'))
            area = (5 * lado**2) / (4 * math.tan(math.pi / 5))
            resultado = "Área del pentágono es: {}".format(round(area, 2))

        else:
            resultado = "Selecciona una figura y completa los campos."

    return render_template("figuras.html", resultado=resultado)


if __name__ == '__main__':
    app.run(debug=True)


