from flask import Flask, render_template_string, request
import requests

app = Flask(__name__)
BASE_BODEGA = "http://localhost:5003"
BASE_ENTREGAS = "http://localhost:5005"

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cliente Web PoliMarket</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
<div class="container mt-5">
    <h1 class="text-center mb-4">Cliente Web PoliMarket</h1>
    <div class="row">
        <!-- Consulta de Stock -->
        <div class="col-md-6">
            <div class="card shadow-sm mb-4">
                <div class="card-header bg-primary text-white">
                    Consulta de Stock
                </div>
                <div class="card-body">
                    <form action="/stock" method="get">
                        <button type="submit" class="btn btn-primary w-100">Consultar Stock</button>
                    </form>
                </div>
            </div>
        </div>
        <!-- Registrar Entrega -->
        <div class="col-md-6">
            <div class="card shadow-sm mb-4">
                <div class="card-header bg-success text-white">
                    Registrar Entrega
                </div>
                <div class="card-body">
                    <form action="/entrega" method="post">
                        <div class="mb-3">
                            <label class="form-label">Producto</label>
                            <input type="text" name="producto" class="form-control" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label">Cantidad</label>
                            <input type="number" name="cantidad" class="form-control" required>
                        </div>
                        <button type="submit" class="btn btn-success w-100">Registrar</button>
                    </form>
                </div>
            </div>
        </div>
    </div>
    <!-- Resultado -->
    <div class="card shadow-sm">
        <div class="card-header bg-info text-white">
            Resultado
        </div>
        <div class="card-body">
            <div>{{ resultado|safe }}</div>
        </div>
    </div>
</div>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
"""

@app.route("/", methods=["GET"])
def home():
    return render_template_string(HTML, resultado="")

@app.route("/stock", methods=["GET"])
def stock():
    try:
        response = requests.get(f"{BASE_BODEGA}/consultar_stock")
        data = response.json()
        resultado = f"<h5>{data['mensaje']}</h5><ul class='list-group'>"
        for item in data['stock']:
            resultado += f"<li class='list-group-item'>{item}</li>"
        resultado += "</ul>"
    except Exception as e:
        resultado = f"<div class='alert alert-danger'>Error consultando stock: {e}</div>"
    return render_template_string(HTML, resultado=resultado)

@app.route("/entrega", methods=["POST"])
def entrega():
    producto = request.form.get("producto")
    cantidad = request.form.get("cantidad")
    try:
        response = requests.post(f"{BASE_ENTREGAS}/registrar_entrega", json={"producto": producto, "cantidad": cantidad})
        data = response.json()
        if "error" in data:
            resultado = f"<div class='alert alert-danger'>{data['error']}</div>"
        else:
            resultado = f"<div class='alert alert-success'>{data['mensaje']}</div>"
            resultado += "<h6>Historial de entregas:</h6><ul class='list-group'>"
            for e in data['historial']:
                resultado += f"<li class='list-group-item'>{e['producto']} - {e['cantidad']}</li>"
            resultado += "</ul>"
    except Exception as e:
        resultado = f"<div class='alert alert-danger'>Error registrando entrega: {e}</div>"
    return render_template_string(HTML, resultado=resultado)

if __name__ == "__main__":
    app.run(port=5009)
