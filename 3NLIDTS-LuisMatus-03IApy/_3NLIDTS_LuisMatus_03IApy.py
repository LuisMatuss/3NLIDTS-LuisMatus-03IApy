


import tkinter as tk
from tkinter import messagebox
from tkinter import ttk  # <- Import necesario para Combobox

def convertir():
    try:
        valor = float(entry_valor.get())
    except ValueError:
        messagebox.showerror("Error", "Ingresa un numero valido")
        return

    origen = combo_origen.get()
    destino = combo_destino.get()
    
    if origen == destino:
        resultado = valor
    else:
        # Convertimos primero a Celsius
        if origen == "Celsius":
            c = valor
        elif origen == "Fahrenheit":
            c = (valor - 32) * 5/9
        elif origen == "Kelvin":
            c = valor - 273.15
        elif origen == "Rankine":
            c = (valor - 491.67) * 5/9
        
        # Convertimos desde Celsius al destino
        if destino == "Celsius":
            resultado = c
        elif destino == "Fahrenheit":
            resultado = c * 9/5 + 32
        elif destino == "Kelvin":
            resultado = c + 273.15
        elif destino == "Rankine":
            resultado = (c + 273.15) * 9/5
    
    entry_resultado.config(state="normal")
    entry_resultado.delete(0, tk.END)
    entry_resultado.insert(0, f"{resultado:.2f}")
    entry_resultado.config(state="readonly")
    
    historial.insert(tk.END, f"{valor} {origen} -> {resultado:.2f} {destino}")

def limpiar():
    entry_valor.delete(0, tk.END)
    entry_resultado.config(state="normal")
    entry_resultado.delete(0, tk.END)
    entry_resultado.config(state="readonly")

def limpiar_historial():
    historial.delete(0, tk.END)

# Ventana principal
ventana = tk.Tk()
ventana.title("Conversor de Temperatura Avanzado")
ventana.geometry("450x400")
ventana.resizable(False, False)

# Entradas y etiquetas
tk.Label(ventana, text="Valor:").grid(row=0, column=0, padx=10, pady=10)
entry_valor = tk.Entry(ventana)
entry_valor.grid(row=0, column=1, padx=10, pady=10)

tk.Label(ventana, text="De:").grid(row=1, column=0, padx=10, pady=10)
combo_origen = ttk.Combobox(ventana, values=["Celsius", "Fahrenheit", "Kelvin", "Rankine"])
combo_origen.current(0)
combo_origen.grid(row=1, column=1, padx=10, pady=10)

tk.Label(ventana, text="A:").grid(row=2, column=0, padx=10, pady=10)
combo_destino = ttk.Combobox(ventana, values=["Celsius", "Fahrenheit", "Kelvin", "Rankine"])
combo_destino.current(1)
combo_destino.grid(row=2, column=1, padx=10, pady=10)

tk.Label(ventana, text="Resultado:").grid(row=3, column=0, padx=10, pady=10)
entry_resultado = tk.Entry(ventana, state="readonly")
entry_resultado.grid(row=3, column=1, padx=10, pady=10)

# Botones
tk.Button(ventana, text="Convertir", command=convertir).grid(row=4, column=0, columnspan=2, pady=10)
tk.Button(ventana, text="Limpiar", command=limpiar).grid(row=5, column=0, pady=5)
tk.Button(ventana, text="Limpiar Historial", command=limpiar_historial).grid(row=5, column=1, pady=5)

# Historial
tk.Label(ventana, text="Historial de conversiones:").grid(row=6, column=0, columnspan=2)
historial = tk.Listbox(ventana, width=50)
historial.grid(row=7, column=0, columnspan=2, padx=10, pady=10)

ventana.mainloop()
