
import requests

BASE_RH = "http://localhost:5001"
BASE_VENTAS = "http://localhost:5002"

def registrar_vendedor():
    id_vendedor = input("ID del vendedor: ")
    nombre = input("Nombre del vendedor: ")
    response = requests.post(f"{BASE_RH}/registrar_vendedor", json={"id": id_vendedor, "nombre": nombre})
    print(response.json())

def autorizar_vendedor():
    id_vendedor = input("ID del vendedor a autorizar: ")
    response = requests.post(f"{BASE_RH}/autorizar_vendedor", json={"id": id_vendedor})
    print(response.json())

def consultar_clientes():
    response = requests.get(f"{BASE_VENTAS}/consultar_clientes")
    print("Clientes:", response.json())

def registrar_venta():
    id_cliente = input("ID del cliente: ")
    producto = input("Producto: ")
    cantidad = int(input("Cantidad: "))
    response = requests.post(f"{BASE_VENTAS}/registrar_venta", json={"cliente": id_cliente, "producto": producto, "cantidad": cantidad})
    print(response.json())

if __name__ == "__main__":
    while True:
        print("\n1. Registrar vendedor\n2. Autorizar vendedor\n3. Consultar clientes\n4. Registrar venta\n5. Salir")
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            registrar_vendedor()
        elif opcion == "2":
            autorizar_vendedor()
        elif opcion == "3":
            consultar_clientes()
        elif opcion == "4":
            registrar_venta()
        elif opcion == "5":
            break
        else:
            print("Opción inválida, intente nuevamente.")
        

