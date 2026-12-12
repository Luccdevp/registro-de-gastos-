import math
from flask import Flask, render_template, request

app = Flask(__name__)

CATEGORIAS = ["Comida", "Salida", "Ocio", "Transporte", "Otros"]
MONTO_MAX = 100000      # tope razonable por gasto
PRODUCTO_MAX = 100      # largo máximo del nombre
PRESUPUESTO_DIARIO = 50.00  # fijo por ahora; luego será configurable

gastos = []  # lista en memoria: se borra al apagar la app

@app.route("/", methods=["GET", "POST"])
def inicio():
    error = None
    if request.method == "POST":
        categoria = request.form.get("categoria", "")
        producto = request.form.get("producto", "").strip()
        monto_texto = request.form.get("monto", "").strip().replace(",", ".")

        try:
            monto = float(monto_texto)
        except ValueError:
            monto = None

        if categoria not in CATEGORIAS:
            error = "Elige una categoría de la lista."
        elif producto == "" or len(producto) > PRODUCTO_MAX:
            error = f"Escribe qué compraste (máximo {PRODUCTO_MAX} letras)."
        elif monto is None or not math.isfinite(monto):
            error = "El monto debe ser un número, por ejemplo 2.50."
        elif monto <= 0 or monto > MONTO_MAX:
            error = f"El monto debe ser mayor que 0 y no pasar de {MONTO_MAX}."
        else:
            gastos.append({"categoria": categoria, "producto": producto, "monto": monto})

    total = sum(g["monto"] for g in gastos)
    restante = PRESUPUESTO_DIARIO - total
    return render_template(
        "inicio.html",
        gastos=gastos, total=total, categorias=CATEGORIAS,
        error=error, presupuesto=PRESUPUESTO_DIARIO, restante=restante,
    )

if __name__ == "__main__":
    app.run(debug=True, port=5001)