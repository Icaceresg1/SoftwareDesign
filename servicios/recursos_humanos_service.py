from flask import Flask, request, jsonify

app = Flask(__name__)
vendedores = {}

@app.route('/registrar_vendedor', methods=['POST'])
def registrar_vendedor():
    data = request.json
    id_vendedor = data.get('id')
    nombre = data.get('nombre')
    vendedores[id_vendedor] = {"nombre": nombre, "autorizado": False}
    return jsonify({"mensaje": "Vendedor registrado"}), 201

@app.route('/autorizar_vendedor', methods=['POST'])
def autorizar_vendedor():
    data = request.json
    id_vendedor = data.get('id')
    if id_vendedor in vendedores:
        vendedores[id_vendedor]['autorizado'] = True
        return jsonify({"mensaje": "Vendedor autorizado"}), 200
    return jsonify({"error": "Vendedor no encontrado"}), 404

if __name__ == '__main__':
    app.run(port=5001)
