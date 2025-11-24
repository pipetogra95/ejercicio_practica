from auth import login
from visitors import menu_visitantes
from artifacts import menu_artefactos

def main():
    if login():
        while True:
            print("\n--- GALACTIC LIBRARY KEEPER ---")
            print("1. Gestión de Visitantes")
            print("2. Gestión de Artefactos")
            print("3. Salir")
            op = input("Seleccione opción: ")

            if op == "1":
                menu_visitantes()
            elif op == "2":
                menu_artefactos()
            elif op == "3":
                print("Adiós.")
                break
            else:
                print("Opción inválida.")

if __name__ == "__main__":
    main()
