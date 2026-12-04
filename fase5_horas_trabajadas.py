# Fase 5 - Problema 5: Horas trabajadas por recurso
# David Esteban Osorio Losada - Grupo 213022_744
import tkinter as tk
from tkinter import ttk, messagebox

DIAS = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes"]
# Matriz con 4 recursos: [Nombre, Lunes, Martes, Miercoles, Jueves, Viernes]
equipo = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Carlos", 10, 9, 9, 8, 8],
    ["Laura", 7, 8, 6, 8, 7],
    ["Pedro", 9, 10, 9, 9, 8],
]


def calcular_jornada(fila):
    total = 0
    for horas in fila[1:]:
        total += horas
    if total > 40:
        return total, "Sobretiempo"
    return total, "Horario estandar"


def mostrar(fila):
    total, clasificacion = calcular_jornada(fila)
    tabla.insert("", "end", values=fila + [total, clasificacion], tags=(clasificacion,))


def registrar():
    nombre = entrada_nombre.get().strip()
    try:
        horas = [float(e.get()) for e in entradas_dias]
    except ValueError:
        messagebox.showerror("Error", "Ingrese numeros validos en todos los dias.")
        return
    if nombre == "" or any(h < 0 or h > 24 for h in horas):
        messagebox.showerror("Error", "Ingrese un nombre y horas entre 0 y 24.")
        return
    horas = [int(h) if h.is_integer() else h for h in horas]
    fila = [nombre] + horas
    equipo.append(fila)
    mostrar(fila)
    for e in [entrada_nombre] + entradas_dias:
        e.delete(0, tk.END)


def limpiar():
    equipo.clear()
    tabla.delete(*tabla.get_children())


# Interfaz
ventana = tk.Tk()
ventana.title("Control de Jornada Laboral")
ventana.configure(bg="#0b2340")
estilo = ttk.Style()
estilo.theme_use("clam")
estilo.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#7ac143")
estilo.configure("Treeview", font=("Segoe UI", 10), rowheight=28)

tk.Label(ventana, text="Calculadora de jornada laboral semanal", font=("Segoe UI", 16, "bold"),
         fg="white", bg="#0b2340").pack(pady=(15, 10))

formulario = tk.Frame(ventana, bg="#0b2340")
formulario.pack(padx=15)
tk.Label(formulario, text="Nombre", fg="white", bg="#0b2340").grid(row=0, column=0)
entrada_nombre = tk.Entry(formulario, width=18)
entrada_nombre.grid(row=1, column=0, padx=4)
entradas_dias = []
for i, dia in enumerate(DIAS):
    tk.Label(formulario, text=dia, fg="white", bg="#0b2340").grid(row=0, column=i + 1)
    e = tk.Entry(formulario, width=8, justify="center")
    e.grid(row=1, column=i + 1, padx=4)
    entradas_dias.append(e)

botones = tk.Frame(ventana, bg="#0b2340")
botones.pack(pady=10)
tk.Button(botones, text="Calcular y registrar", command=registrar, bg="#7ac143", fg="white",
          font=("Segoe UI", 10, "bold"), width=18).pack(side="left", padx=5)
tk.Button(botones, text="Limpiar tabla", command=limpiar, width=12).pack(side="left", padx=5)

columnas = ("Recurso", "Lun", "Mar", "Mie", "Jue", "Vie", "Total", "Clasificacion")
tabla = ttk.Treeview(ventana, columns=columnas, show="headings", height=6)
for col in columnas:
    tabla.heading(col, text=col)
    tabla.column(col, width=130 if col in ("Recurso", "Clasificacion") else 55, anchor="center")
tabla.tag_configure("Sobretiempo", background="#f8d7da")
tabla.tag_configure("Horario estandar", background="#d4edda")
tabla.pack(padx=15, pady=(0, 15))

for fila in equipo:  # Muestra los 4 recursos iniciales
    mostrar(fila)

ventana.mainloop()
