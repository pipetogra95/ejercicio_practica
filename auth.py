import csv

def login(rec=3):
    if rec == 0:
        print("Acceso denegado.")
        return False

    user = input("ID Administrador: ")
    clave = input("Contraseña: ")

    try:
        with open('admin_access.csv', newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row["username"] == user and row["password"] == clave:
                    print("Acceso concedido.")
                    return True
    except FileNotFoundError:
        print("Falta admin_access.csv")

    print("Credenciales incorrectas. Intentos restantes:", rec-1)
    return login(rec-1)