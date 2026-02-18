from flask import Flask, render_template, request, jsonify
import sympy as sp
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import io
import base64

app = Flask(__name__, template_folder="../templates", static_folder="../static")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/resolver", methods=["POST"])
def resolver():
    try:
        ecuacion = request.json["ecuacion"]
        x = sp.symbols('x')
        y = sp.Function('y')

        eq = sp.sympify(ecuacion)
        solucion = sp.dsolve(eq)

        # Procedimiento básico
        procedimiento = f"""
        1️⃣ Se identifica la ecuación diferencial.
        2️⃣ Se aplica el método adecuado con SymPy.
        3️⃣ Se obtiene la solución general.
        """

        # Graficar solución
        f_lambd = sp.lambdify(x, solucion.rhs, "numpy")
        x_vals = np.linspace(-10, 10, 400)
        y_vals = f_lambd(x_vals)

        plt.figure()
        plt.plot(x_vals, y_vals)
        plt.title("Gráfica de la Solución")
        plt.grid()

        buffer = io.BytesIO()
        plt.savefig(buffer, format="png")
        buffer.seek(0)
        imagen = base64.b64encode(buffer.getvalue()).decode()

        return jsonify({
            "solucion": str(solucion),
            "procedimiento": procedimiento,
            "grafica": imagen
        })

    except Exception as e:
        return jsonify({"error": str(e)})

app = app
