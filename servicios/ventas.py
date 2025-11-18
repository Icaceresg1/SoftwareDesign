from flask import Flask, request, jsonify

app = Flask(__name__)

# Datos simulados
ventas = []
clientes = [
    {"id": "1", "nombre": "Cliente A"},
    {"id": "2", "nombre": "Cliente B"},
    {"id": "3", "nombre": "Cliente C"}
]
productos = [
    {"id": "101", "nombre": "Producto X", "precio": 100},
    {"id": "102", "nombre": "Producto Y", "precio": 200},
    {"id": "103", "nombre": "Producto Z", "precio": 150}
]

# Endpoint para registrar una venta
@app.route('/registrar_venta', methods=['POST'])
def registrar_venta():
    data = request.json
    cliente = data.get("cliente")
    producto = data.get("producto")
    cantidad = data.get("cantidad")

    # Validar cliente
    cliente_existente = next((c for c in clientes if c["id"] == cliente), None)
    if not cliente_existente:
        return jsonify({"error": "Cliente no encontrado"}), 404

    # Validar producto
    producto_existente = next((p for p in productos if p["nombre"] == producto), None)
    if not producto_existente:
        return jsonify({"error": "Producto no encontrado"}), 404

    # Calcular total
    total = producto_existente["precio"] * cantidad

    # Registrar venta
    venta = {
        "cliente": cliente_existente["nombre"],
        "producto": producto_existente["nombre"],
        "cantidad": cantidad,
        "total": total
    }
    ventas.append(venta)

    return jsonify({"mensaje": "Venta registrada", "detalle": venta}), 201

# Endpoint para consultar clientes
@app.route('/consultar_clientes', methods=['GET'])
def consultar_clientes():
    return jsonify(clientes), 200

# Endpoint para consultar productos
@app.route('/consultar_productos', methods=['GET'])
def consultar_productos():
    return jsonify(productos), 200

if __name__ == '__main__':
    app.run(port=5002)