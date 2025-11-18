from flask import Flask, request, jsonify

app = Flask(__name__)
proveedores = []
productos_proveedor = [{"id": 201, "nombre": "Producto Z", "precio": 150}]

@app.route('/registrar_proveedor', methods=['POST'])
def registrar_proveedor():
    data = request.json
    proveedores.append(data)
    return jsonify({"mensaje": "Proveedor registrado"}), 201

@app.route('/consultar_productos', methods=['GET'])
def consultar_productos():
    return jsonify(productos_proveedor), 200

if __name__ == '__main__':
    app.run(port=5004)
