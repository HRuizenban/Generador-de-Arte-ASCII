# Importamos la librería tkinter para crear la interfaz gráfica
import tkinter as tk

# Estas herramientas sirven para abrir ventanas de guardar archivos
# y mostrar mensajes de aviso
from tkinter import filedialog, messagebox

# Importamos time para poder hacer pausas para la animación de carga mfalsa
import time


# Lista donde guardaremos todos los artes que se van generando
galeria = []

# Variable donde guardamos el arte que se está mostrando actualmente
arte_actual = ""


# ================
# BARRA DE CARGA
# ================

# Esta función crea una animación simple de carga
# Simula que el programa está trabajando antes de mostrar el arte
def animacion_carga():

    # Borra lo que haya en el área de resultados
    resultado.delete("1.0", tk.END)

    # Este ciclo hace que la barra se vaya llenando poco a poco
    for i in range(21):

        # Creamos la barra usando bloques █
        barra = "[" + "█"*i + " "*(20-i) + "]"

        # Limpiamos la pantalla de resultados
        resultado.delete("1.0", tk.END)

        # Insertamos el texto de carga con la barra
        resultado.insert(
            tk.END,
            f"""
CARGANDO ARTE...

{barra}
"""
        )

        # Actualiza la ventana para que se vea la animación
        ventana.update()

        # Pequeña pausa para que la animación sea visible
        time.sleep(0.05)


# ====================
# FORMAS GEOMETRICAS
# ===================

# Función que genera un triángulo usando símbolos ▲
def generar_triangulo(altura):

    arte = ""

    # Este ciclo crea cada fila del triángulo
    for i in range(1, altura+1):
        arte += "▲"*i + "\n"

    return arte


# Función que genera un cuadrado
def generar_cuadrado(lado):

    arte = ""

    # Recorremos cada fila del cuadrado
    for i in range(lado):

        # Si es la primera o última fila se llena completo
        if i == 0 or i == lado-1:
            arte += "■"*lado + "\n"
        else:
            # Las filas del medio tienen espacios dentro
            arte += "■" + " "*(lado-2) + "■\n"

    return arte


# Función que genera una pirámide
def generar_piramide(altura):

    arte = ""

    # Creamos cada nivel de la pirámide
    for i in range(altura):

        # Espacios para centrar la figura
        espacios = " "*(altura-i-1)

        # Cantidad de triángulos que lleva la fila
        estrellas = "▲"*(2*i+1)

        arte += espacios + estrellas + "\n"

    return arte


# =========
# BANNERS
# =========

# Banner simple usando =
def banner_simple(texto):

    # Calcula la longitud de la línea según el texto
    linea = "="*(len(texto)+6)

    return f"""
{linea}
|| {texto} ||
{linea}
"""


# Banner con estilo medio usando estrellas
def banner_medio(texto):

    linea = "★"*(len(texto)+8)

    return f"""
{linea}
★★  {texto}  ★★
{linea}
"""


# Banner más elaborado
def banner_complejo(texto):

    # Calcula el ancho total
    ancho = len(texto) + 12

    # Línea decorativa
    linea = "✦"*ancho

    # Centra el texto
    texto_centrado = texto.center(ancho-4)

    return f"""
{linea}
✦ {texto_centrado} ✦
{linea}
"""


# =======================
# TABLAS DE MULTIPLICAR
# =======================

# Función que genera una tabla de multiplicar
def generar_tabla(numero):

    tabla = "\n"

    # Encabezado decorado
    tabla += "+" + "-"*22 + "+\n"
    tabla += f"|   TABLA DEL {numero:^5}      |\n"
    tabla += "+" + "-"*22 + "+\n"

    # Ciclo que hace las multiplicaciones del 1 al 10
    for i in range(1,11):

        resultado = numero*i

        # Se muestra cada operación alineada
        tabla += f"| {numero:>2} x {i:<2} = {resultado:<3}        |\n"

    tabla += "+" + "-"*22 + "+\n"

    return tabla


# =======
# ARTE
# =======

# Arte de un corazón
def arte_corazon():

    return """
   ***     ***
  *****   *****
 ******* *******
 ***************
  *************
   ***********
    *********
     *******
      *****
       ***
        *
"""


# Arte de un gato
def arte_gato():

    return r"""
 /\_/\ 
( o.o )
 > ^ <
"""


# Arte de una flor
def arte_Flor():

    return """
       .-.
  .-(   )-.
 (   \ /   )
  '-.( ).-'
      '
      |
     / \
"""


# Arte de un carro
def arte_carro():

    return """
      ______
 ____/|_||_\\___
(   _        _ )
=`-(_)--(_)--(_)
"""


# Arte de un dinosaurio
def arte_dinosaurio():

    return r"""
           __
          / _)
   .-^^^-/ /
__/       /
<__.|_|-|_|
"""


# ==============
# MOSTRAR ARTE
# =============

# Esta función muestra el arte en la pantalla
def mostrar_arte(arte):

    global arte_actual

    # Guardamos el arte actual
    arte_actual = arte

    # Limpiamos la pantalla
    resultado.delete("1.0", tk.END)

    # Mostramos el arte
    resultado.insert(tk.END, arte)

    # También lo guardamos en la galería
    galeria.append(arte)


# ========
# BOTONES
# ========

# Cada botón llama a una función diferente

def boton_triangulo():

    animacion_carga()

    altura = int(entry_altura.get())

    mostrar_arte(generar_triangulo(altura))


def boton_cuadrado():

    animacion_carga()

    lado = int(entry_altura.get())

    mostrar_arte(generar_cuadrado(lado))


def boton_piramide():

    animacion_carga()

    altura = int(entry_altura.get())

    mostrar_arte(generar_piramide(altura))


def boton_banner():

    animacion_carga()

    texto = entry_texto.get()

    estilo = estilo_banner.get()

    # Dependiendo del estilo se genera un banner diferente
    if estilo == 1:
        arte = banner_simple(texto)

    elif estilo == 2:
        arte = banner_medio(texto)

    else:
        arte = banner_complejo(texto)

    mostrar_arte(arte)


def boton_tabla():

    animacion_carga()

    numero = int(entry_numero.get())

    mostrar_arte(generar_tabla(numero))


def boton_corazon():

    animacion_carga()
    mostrar_arte(arte_corazon())


def boton_gato():

    animacion_carga()
    mostrar_arte(arte_gato())


def boton_Flor():

    animacion_carga()
    mostrar_arte(arte_Flor())


def boton_carro():

    animacion_carga()
    mostrar_arte(arte_carro())


def boton_dinosaurio():

    animacion_carga()
    mostrar_arte(arte_dinosaurio())


# ==============
# GUARDAR ARTE
# ==============

# Permite guardar el arte actual en un archivo .txt
def guardar_arte():

    # Si no hay arte se muestra un aviso
    if arte_actual == "":
        messagebox.showwarning("Aviso","No hay arte para guardar")
        return

    # Abre una ventana para elegir dónde guardar
    ruta = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Archivo de texto","*.txt")]
    )

    # Si el usuario eligió una ruta se guarda el archivo
    if ruta:

        with open(ruta,"w",encoding="utf-8") as f:
            f.write(arte_actual)


# =========
# GALERIA
# =========

# Muestra todos los artes que se han generado
def ver_galeria():

    resultado.delete("1.0", tk.END)

    for i,arte in enumerate(galeria):

        resultado.insert(tk.END,f"\nARTE {i+1}\n")
        resultado.insert(tk.END,arte)


# Limpia la galería
def limpiar_galeria():

    galeria.clear()

    resultado.delete("1.0", tk.END)
    resultado.insert(tk.END,"Galería limpiada")


# ===========
# UI 
# ===========

# Creamos la ventana principal
ventana = tk.Tk()

ventana.title("Generador ASCII Matrix")

# Tamaño de la ventana
ventana.geometry("1000x700")

# Color de fondo
ventana.configure(bg="black")


# Título grande en la parte superior
titulo = tk.Label(
    ventana,
    text="GENERADOR DE ARTE ASCII",
    font=("Consolas",20),
    fg="#00FF00",
    bg="black"
)

titulo.pack(pady=10)


# Panel donde están los campos de entrada
panel = tk.Frame(ventana,bg="black")
panel.pack()


# Campo para altura
tk.Label(panel,text="Altura",fg="#00FF00",bg="black").grid(row=0,column=0)
entry_altura = tk.Entry(panel)
entry_altura.grid(row=0,column=1)


# Campo para texto del banner
tk.Label(panel,text="Texto",fg="#00FF00",bg="black").grid(row=1,column=0)
entry_texto = tk.Entry(panel)
entry_texto.grid(row=1,column=1)


# Campo para número de tabla
tk.Label(panel,text="Número",fg="#00FF00",bg="black").grid(row=2,column=0)
entry_numero = tk.Entry(panel)
entry_numero.grid(row=2,column=1)


# Variable que guarda el estilo de banner elegido
estilo_banner = tk.IntVar()
estilo_banner.set(1)


# Botones de selección de banner
tk.Radiobutton(panel,text="Banner Simple",variable=estilo_banner,value=1,fg="#00FF00",bg="black").grid(row=3,column=0)
tk.Radiobutton(panel,text="Banner Medio",variable=estilo_banner,value=2,fg="#00FF00",bg="black").grid(row=3,column=1)
tk.Radiobutton(panel,text="Banner Complejo",variable=estilo_banner,value=3,fg="#00FF00",bg="black").grid(row=3,column=2)


# Panel donde están los botones
botones = tk.Frame(ventana,bg="black")
botones.pack(pady=10)


# Botones para generar figuras
tk.Button(botones,text="Triángulo",command=boton_triangulo).grid(row=0,column=0)
tk.Button(botones,text="Cuadrado",command=boton_cuadrado).grid(row=0,column=1)
tk.Button(botones,text="Pirámide",command=boton_piramide).grid(row=0,column=2)

tk.Button(botones,text="Banner",command=boton_banner).grid(row=1,column=0)
tk.Button(botones,text="Tabla",command=boton_tabla).grid(row=1,column=1)

tk.Button(botones,text="Corazón",command=boton_corazon).grid(row=2,column=0)
tk.Button(botones,text="Gato",command=boton_gato).grid(row=2,column=1)
tk.Button(botones,text="Flor",command=boton_Flor).grid(row=2,column=2)

tk.Button(botones,text="Carro",command=boton_carro).grid(row=3,column=0)
tk.Button(botones,text="Dinosaurio",command=boton_dinosaurio).grid(row=3,column=1)

tk.Button(botones,text="Guardar Arte",command=guardar_arte).grid(row=4,column=0)
tk.Button(botones,text="Ver Galería",command=ver_galeria).grid(row=4,column=1)
tk.Button(botones,text="Limpiar Galería",command=limpiar_galeria).grid(row=4,column=2)


# Área grande donde se muestra el arte generado
resultado = tk.Text(
    ventana,
    height=25,
    width=100,
    font=("Consolas",12),
    bg="black",
    fg="#00FF00",
    insertbackground="#00FF00"
)

resultado.pack(pady=20)


# Inicia el programa
ventana.mainloop()