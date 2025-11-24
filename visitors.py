from storage import leer_csv, escribir_csv

ARCH = 'visitantes.csv'
CAMPOS = ['id','nombre','especie','estado']

def menu_visitantes():
    while True:
        print("\n--- VISITANTES ---")
        print("1. Registrar")
        print("2. Listar")
        print("3. Buscar")
        print("4. Cambiar estado")
        print("5. Eliminar")
        print("6. Volver")
        op = input("Opción: ")

        if op == "1": registrar()
        elif op == "2": listar()
        elif op == "3": buscar()
        elif op == "4": cambiar()
        elif op == "5": eliminar()
        elif op == "6": break
        else: print("Inválido.")

def registrar():
    data = leer_csv(ARCH)
    ids = {v['id'] for v in data}
    new_id = input("ID único: ")
    if new_id in ids:
        print("ID repetido.")
        return
    nombre = input("Nombre: ")
    especie = input("Especie: ")
    estado = "Activo"
    data.append({"id":new_id,"nombre":nombre,"especie":especie,"estado":estado})
    escribir_csv(ARCH, data, CAMPOS)
    print("Registrado.")

def listar():
    for v in leer_csv(ARCH):
        print(tuple(v.values()))

def buscar():
    idb = input("ID: ")
    for v in leer_csv(ARCH):
        if v["id"] == idb:
            print(tuple(v.values()))
            return
    print("No existe.")

def cambiar():
    idb = input("ID: ")
    data = leer_csv(ARCH)
    for v in data:
        if v["id"] == idb:
            v["estado"] = "Retirado" if v["estado"]=="Activo" else "Activo"
            escribir_csv(ARCH, data, CAMPOS)
            print("Actualizado.")
            return
    print("No encontrado.")

def eliminar():
    idb = input("ID: ")
    data = leer_csv(ARCH)
    data = [v for v in data if v["id"] != idb]
    escribir_csv(ARCH, data, CAMPOS)
    print("Eliminado.")
