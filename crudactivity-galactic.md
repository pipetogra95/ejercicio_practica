# **Galactic Library Keeper — Sistema de Gestión de Archivos Interplanetarios**

## **1. Contexto general**

En el año **2487**, la Federación Intergaláctica administra miles de estaciones espaciales donde viajan humanos, androides y otras especies.
Cada estación tiene una **Galactic Library**, un pequeño centro donde se registran:

* Visitantes,
* Artefactos encontrados,
* Misiones completadas,
* Reportes de seguridad.

El problema es que muchas estaciones aún usan terminales viejas que **pierden toda la información cuando se apagan**.
El Consejo quiere modernizar ese sistema mínimo para que al menos **la información quede guardada en archivos CSV**, accesibles incluso después de reiniciar la máquina.

Tu misión es construir el primer módulo del nuevo sistema:
**Galactic Library Keeper**, un software de consola hecho en Python que permita gestionar visitantes y artefactos con persistencia básica.

---

## **2. Objetivo de la actividad**

Desarrollar una aplicación de consola que incluya:

* **Inicio de sesión** con un usuario administrador predefinido en un archivo CSV.
* Uso obligatorio de:

  * **Funciones** (args, kwargs y al menos una recursiva)
  * **Colecciones**: listas, diccionarios, tuplas y sets
  * **Persistencia de datos** usando archivos CSV
* Código separado en múltiples archivos para facilitar organización.

---

## **3. Requisitos funcionales**

### **3.1 Inicio de sesión del Administrador**

1. Debe existir un archivo `admin_access.csv` con un único usuario administrador:

   * Columnas sugeridas: `username,password,role`
   * Rol debe ser siempre: `SUPERADMIN`
2. Al iniciar el sistema, se pide:

   * ID de administrador
   * Contraseña
3. Si no coincide con el CSV → acceso denegado.
4. Permitir reintentar el login usando **una función recursiva**.

---

### **3.2 Módulo de Visitantes Intergalácticos**

Los visitantes pueden ser humanos, androides o de otras especies.

El sistema debe permitir:

#### **1. Registrar visitante**

* Datos mínimos:

  * ID único
  * Nombre
  * Especie
  * Estado (Activo / Retirado)
* Un visitante se representa como un **diccionario**.
* El ID debe ser único → usa un **set** para validar.
* Guardar cada visitante como una fila en `visitantes.csv`.

#### **2. Listar visitantes**

* Leer el CSV.
* Mostrar los datos en forma de **tuplas** (para no alterarlos al mostrarlos).

#### **3. Buscar visitante por ID**

* Si existe → mostrar datos.
* Si no → informar.

#### **4. Actualizar estado**

* Cambiar entre: Activo / Retirado.
* Reescribir el CSV.

#### **5. Eliminar visitante**

* Opción A: eliminar fila.
* Opción B: marcar “Eliminado”.
* Debes explicar tu decisión en el README.

#### **6. Estadísticas**

* Total de visitantes.
* Visitantes por especie.
* Visitantes activos vs retirados.
* Aquí debes usar **diccionarios** y **sets**.

---

### **3.3 Módulo de Artefactos Recuperados**

La Federación también quiere registrar objetos encontrados en misiones.

Opciones:

1. Registrar artefacto
2. Listar artefactos
3. Buscar artefacto
4. Clasificar artefactos por rareza (usa `**kwargs`)
5. Mostrar estadísticas
6. Eliminar artefacto

Archivo: `artefactos.csv`

Datos sugeridos para cada artefacto:

* Código único
* Descripción
* Nivel de rareza (Bajo, Medio, Alto, Prohibido)
* Estatus (Almacenado / En Estudio / Destruido)

---

## **4. Requisitos técnicos obligatorios**

### **4.1 Colecciones**

Debes usar:

* **Listas:** para cargar visitantes y artefactos desde CSV.
* **Diccionarios:** para representar cada visitante/artefacto.
* **Tuplas:** para mostrar datos que no deben modificarse.
* **Sets:** para manejar IDs únicos y evitar duplicados.

### **4.2 Funciones**

Debes tener:

* Funciones separadas para cada acción del sistema.
* Al menos una función con `*args`.
* Al menos una función con `**kwargs`.
* Al menos **una función recursiva** (ideal para reintentos de login, o para contar elementos).

### **4.3 Persistencia con CSV**

* Leer todos los CSV cuando sea necesario.
* Agregar y reescribir datos en los archivos.
* Garantizar que, si la terminal se apaga, los datos queden guardados.

---

## **5. Organización mínima del proyecto**

Se sugiere:

* `main.py` → menú principal
* `auth.py` → inicio de sesión
* `storage.py` → leer/escribir CSV
* `visitors.py` → lógica de gestión de visitantes
* `artifacts.py` → lógica de artefactos
* `utils.py` → funciones auxiliares (`args`, `kwargs`, recursividad)

---

## **6. Entregables**

1. Proyecto completo en Python.
2. Archivos CSV (`admin_access.csv`, `visitantes.csv`, `artefactos.csv`).
3. Archivo `README.md` explicando:

   * Qué hace la aplicación
   * Qué colecciones usa y dónde
   * Qué funciones usan args, kwargs y recursividad
   * Cómo funciona la persistencia
4. Diagrama de flujo simple del sistema.

---
