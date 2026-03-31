from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    resultado = None
    cor = None
    pontos_map = {
        "V": 10,
        "E": 5,
        "D": -2
    }

    if request.method == "POST":
        pontos = 0

        for i in range(1, 11):
            resposta = request.form.get(f"q{i}")

            if resposta:
                pontos += pontos_map[resposta]

        if pontos >= 60:
            resultado = "Subiu de Patente"
            cor = "green"
        elif 21 <= pontos <= 59:
            resultado = "Permanece na Patente atual"
            cor = "yellow"
        else:
            resultado = "Desceu de Patente"
            cor = "red"

    return render_template("index.html", resultado=resultado, cor=cor)

if __name__ == "__main__":
    app.run(debug=True)