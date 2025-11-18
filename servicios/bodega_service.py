from flask import Flask, request, jsonify

app = Flask(__name__)
stock = {"Producto X": 50, "Producto Y": 30}

@app.route('/consultar_stock', methods=['GET'])

def consultar_stock():
    stock = ["Manzanas", "Peras", "Naranjas"]
    return jsonify({"mensaje": "Stock disponible", "stock": stock})

@app.route('/actualizar_stock', methods=['POST'])
def actualizar_stock():
    data = request.json
    producto = data.get('producto')
    cantidad = data.get('cantidad')
    if producto in stock:
        stock[producto] += cantidad
        return jsonify({"mensaje": "Stock actualizado"}), 200
    return jsonify({"error": "Producto no encontrado"}), 404

if __name__ == '__main__':
    app.run(port=5003)
