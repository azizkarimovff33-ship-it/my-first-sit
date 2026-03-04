from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/bmi", methods=["GET", "POST"])
def bmi():
    result = None
    if request.method == "POST":
        try:
            weight = float(request.form["weight"])
            height = float(request.form["height"]) / 100
            bmi_value = round(weight / (height ** 2), 2)

            if bmi_value < 18.5:
                category = "Недостаток веса"
            elif bmi_value < 30:
                category = "Норма"
            else:
                category = "Ожирение"

            result = f"Ваш ИМТ: {bmi_value} ({category})"
        except:
            result = "Ошибка ввода"

    return render_template("bmi.html", result=result)

@app.route("/convert", methods=["GET", "POST"])
def convert():
    result = None
    if request.method == "POST":
        try:
            number = int(request.form["number"])
            system = request.form["system"]

            if system == "bin":
                result = bin(number)[2:]
            elif system == "oct":
                result = oct(number)[2:]
            elif system == "hex":
                result = hex(number)[2:].upper()
        except:
            result = "Ошибка ввода"

    return render_template("convert.html", result=result)

@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404

if __name__ == "__main__":
    app.run(debug=True)