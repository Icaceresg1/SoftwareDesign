from flask import Flask, request, jsonify

app = Flask(__name__)
entregas = []

historial = []

@app.route("/registrar_entrega", methods=["POST"])
def registrar_entrega():
    data = request.get_json()
    producto = data.get("producto")
    cantidad = data.get("cantidad")
    if not producto or not cantidad:
        return jsonify({"error": "Datos incompletos"}), 400
    historial.append({"producto": producto, "cantidad": cantidad})
    return jsonify({"mensaje": "Entrega registrada", "historial": historial})

@app.route('/consultar_pedidos', methods=['GET'])
def consultar_pedidos():
    return jsonify(entregas), 200

if __name__ == '__main__':
    app.run(port=5005)
