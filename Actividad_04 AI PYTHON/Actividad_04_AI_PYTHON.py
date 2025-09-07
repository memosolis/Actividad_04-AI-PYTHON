## 30LIDS-GuillermoSolis-03Python
## Formulario de registro almacenamiento en TXT con validacion y mejoras

import tkinter as tk
from tkinter import messagebox
from datetime import datetime

### ---------------- FUNCIONES ----------------

def limpiar_campo():
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    var_genero.set(0)

def borrar_fun():
    limpiar_campo()

def validar_campos():
    if (not tbNombre.get().strip() or
        not tbApellidos.get().strip() or
        not tbEdad.get().strip() or
        not tbEstatura.get().strip() or
        not tbTelefono.get().strip() or
        var_genero.get() == 0):
        messagebox.showwarning("Validacion", "Por favor completa todos los campos.")
        return False

    # Validacion de numeros
    if not tbEdad.get().isdigit() or not tbTelefono.get().isdigit():
        messagebox.showerror("Error de formato", "La edad y el telefono deben ser numericos.")
        return False

    return True

def obtener_datos():
    nombres = tbNombre.get().strip()
    apellidos = tbApellidos.get().strip()
    edad = tbEdad.get().strip()
    estatura = tbEstatura.get().strip()
    telefono = tbTelefono.get().strip()

    genero = "Hombre" if var_genero.get() == 1 else "Mujer"

    datos = (
        f"Nombres: {nombres}\n"
        f"Apellidos: {apellidos}\n"
        f"Edad: {edad} anios\n"
        f"Estatura: {estatura}\n"
        f"Telefono: {telefono}\n"
        f"Genero: {genero}"
    )
    return datos

def guardar_datos(datos):
    nombre_archivo = f"Registro_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(nombre_archivo, "w") as archivo:
        archivo.write(datos + "\n\n")

    messagebox.showinfo("Informacion", f"Datos guardados con exito en:\n{nombre_archivo}")

def guardar_valores():
    if not validar_campos():
        return

    datos = obtener_datos()
    guardar_datos(datos)

    messagebox.showinfo("Valores ingresados", datos)

    limpiar_campo()

### ---------------- VENTANA ----------------
ventana = tk.Tk()
ventana.geometry("520x580")
ventana.title("Formulario V0.02 - Mejorado con IA")

# Crear variable para el RadioButton
var_genero = tk.IntVar()

# Creacion de etiquetas y campos de entrada
lbNombre = tk.Label(ventana, text="Nombres :")
lbNombre.pack()
tbNombre = tk.Entry(ventana)
tbNombre.pack()

lbApellidos = tk.Label(ventana, text="Apellidos :")
lbApellidos.pack()
tbApellidos = tk.Entry(ventana)
tbApellidos.pack()

lbTelefono = tk.Label(ventana, text="Telefono :")
lbTelefono.pack()
tbTelefono = tk.Entry(ventana)
tbTelefono.pack()

lbEdad = tk.Label(ventana, text="Edad :")
lbEdad.pack()
tbEdad = tk.Entry(ventana)
tbEdad.pack()

lbEstatura = tk.Label(ventana, text="Estatura :")
lbEstatura.pack()
tbEstatura = tk.Entry(ventana)
tbEstatura.pack()

lbGenero = tk.Label(ventana, text="Genero")
lbGenero.pack()
rbHombre = tk.Radiobutton(ventana, text="Hombre", variable=var_genero, value=1)
rbHombre.pack()
rbMujer = tk.Radiobutton(ventana, text="Mujer", variable=var_genero, value=2)
rbMujer.pack()

### ---------------- BOTONES ----------------
btnBorrar = tk.Button(ventana, text="Borrar valores", command=borrar_fun)
btnBorrar.pack()

btnGuardar = tk.Button(ventana, text="Guardar", command=guardar_valores)
btnGuardar.pack()

### ---------------- MAINLOOP ----------------
ventana.mainloop()

