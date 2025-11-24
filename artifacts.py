from storage import leer_csv, escribir_csv

ARCH = 'artefactos.csv'
CAMPOS = ['codigo','descripcion','rareza','estatus']

def menu_artefactos():
    while True:
        print("\n--- ARTEFACTOS ---")
        print("1. Registrar")
        print("2. Listar")
        print("3. Buscar")
        print("4. Clasificar por rareza")
        print("5. Eliminar")
        print("6. Volver")
        op = input("Opción: ")

        if op == "1": registrar()
        elif op == "2": listar()
        elif op == "3": buscar()
        elif op == "4": clasificar()
        elif op == "5": eliminar()
        elif op == "6": break
        else: print("Inválido.")

def registrar():
    data = leer_csv(ARCH)
    codigo = input("Código único: ")
    if any(a["codigo"]==codigo for a in data):
        print("Código repetido.")
        return
    desc = input("Descripción: ")
    rareza = input("Rareza: ")
    estatus = "Almacenado"
    data.append({"codigo":codigo,"descripcion":desc,"rareza":rareza,"estatus":estatus})
    escribir_csv(ARCH, data, CAMPOS)
    print("Registrado.")

def listar():
    for a in leer_csv(ARCH):
        print(tuple(a.values()))

def buscar():
    cod = input("Código: ")
    for a in leer_csv(ARCH):
        if a["codigo"] == cod:
            print(tuple(a.values()))
            return
    print("No encontrado.")

def clasificar(**kwargs):
    target = kwargs.get("rareza") or input("Rareza objetivo: ")
    for a in leer_csv(ARCH):
        if a["rareza"].lower() == target.lower():
            print(tuple(a.values()))

def eliminar():
    cod = input("Código: ")
    data = leer_csv(ARCH)
    data = [a for a in data if a["codigo"] != cod]
    escribir_csv(ARCH, data, CAMPOS)
    print("Eliminado.")
