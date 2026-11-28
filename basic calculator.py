#Jeronimo Andrés Ornelas Trujillo - 202669299

import tkinter as tk #Importar el tkinter

ventana = tk.Tk() #Crear ventana como variable
ventana.geometry("400x600") #Dar dimension a la ventana (x.y)
ventana.title("Calculadora FDPI") #Crear titulo ventana
ventana.config(bg="#252525")

#Reemplazar el numero en pantalla por el seleccionado
def calculos(numero):
    numero_en_pantalla = pantalla_datos["text"] #Extraer el valor en texto

    if numero_en_pantalla == "0" or numero_en_pantalla == "Math ERROR": #Validar alguno de los 2 y que la pantalla sea numero nuevo
        numero_nuevo = numero
    else:
        numero_nuevo = f"{numero_en_pantalla}{numero}" #Concatenar el numero en pantalla con el numero seleccionado

    pantalla_datos.config(text=numero_nuevo) #Reemplazar el numero en pantalla por el concatenado


def operadores(signo):
    numero_en_pantalla = str(pantalla_datos["text"])
    lista_operacion = "".join(numero_en_pantalla).split()
    ultimo_digito = numero_en_pantalla[-1]

    if ultimo_digito == "/" or ultimo_digito == "*" or ultimo_digito == "-" or ultimo_digito == "+" or ultimo_digito == ".":
        pantalla_datos.config(numero_en_pantalla)
    else:
        if resultado == "Math ERROR":
            pantalla_datos.config(text=0)

        if signo == "/":
            pantalla_datos.config(text=f"{numero_en_pantalla}/")
        elif signo == "*":
            pantalla_datos.config(text=f"{numero_en_pantalla}*")
        elif signo == "-":
            pantalla_datos.config(text=f"{numero_en_pantalla}-")
        elif signo == "+":
            pantalla_datos.config(text=f"{numero_en_pantalla}+")
        elif signo == ".":
            numero_en_pantalla = pantalla_datos["text"]
            numero_decimal = f"{numero_en_pantalla}."
            pantalla_datos.config(text=numero_decimal)


def resultado():

    operaciones = pantalla_datos["text"]

    if "/0." in operaciones:
        resultado = eval(operaciones)
        pantalla_resultados.config(text=resultado, font=("Century Gothic", 25))
        pantalla_datos.config(font=("Century Gothic", 15))
    elif "/0" in operaciones:
        pantalla_datos.config(text="Math ERROR", font=("Century Gothic", 25))
    else:
        resultado = eval(operaciones)
        pantalla_resultados.config(text=resultado, font=("Century Gothic", 25))
        pantalla_datos.config(font=("Century Gothic", 15))


def vaciar():
    pantalla_resultados.config(text= "", font=("Arial", 15))
    pantalla_datos.config(text= "0", font=("Arial", 25))


def borrar():
    numero_en_pantalla = pantalla_datos["text"]

    if len(str(numero_en_pantalla)) <= 1 or numero_en_pantalla == "Math ERROR":
        pantalla_datos.config(text="0")
    else:
        pantalla_datos.config(text=str(numero_en_pantalla[:-1]))


def apagar():
    pantalla_datos.config(text="0")
    pantalla_resultados.config(text="")
    ventana.destroy()


#Titulo y pantalla
titulo_calculadora = tk.Label(ventana, text="CALCULADORA", font=("Century Gothic", 25, "bold"), bg="#252525", fg="white").grid(row=0, column=0, columnspan=4) #Crear el titulo dentro de la ventana

pantalla_datos = tk.Label(ventana, text="0", font=("Century Gothic", 25), bg="#252525", fg="#00FF99", padx=5, pady=10)
pantalla_datos.grid(row=1, column=0, columnspan=4, sticky="e") #Pantlla donde se ven las operaciones y resultados

pantalla_resultados = tk.Label(ventana,text="", font=("Century Gothic", 15), bg="#252525",fg="white", padx=5, pady=10)
pantalla_resultados.grid(row=2, column=0, columnspan=4, sticky="e")


#Botones primera fila
btn_borrar = tk.Button(ventana, text="⌫", font=("Century Gothic", 25, "bold"), bg="#555555", fg="white", command=borrar).grid(row=3, column=2, columnspan=2, sticky="nesw")

btn_vaciar = tk.Button(ventana, text="C",font=("Century Gothic", 20, "bold"), bg="#555555", fg="white",command=vaciar).grid(row=3, column=1, sticky="nesw")

btn_apagar = tk.Button(ventana, text="OFF",font=("Century Gothic", 15, "bold"), bg="#CC3333", fg="white",command=apagar).grid(row=3, column=0, sticky="nesw")


#Botones segunda fila
btn_7 = tk.Button(ventana, text="7", font=("Century Gothic", 20, "bold"), bg="#444444", fg="white", command=lambda: calculos(7)).grid(row=4, column=0, sticky="nsew")
btn_8 = tk.Button(ventana, text="8", font=("Century Gothic", 20, "bold"), bg="#444444", fg="white", command=lambda: calculos(8)).grid(row=4, column=1, sticky="nsew")
btn_9 = tk.Button(ventana, text="9", font=("Century Gothic", 20, "bold"), bg="#444444", fg="white", command=lambda: calculos(9)).grid(row=4, column=2, sticky="nsew")
btn_div = tk.Button(ventana, text="/", font=("Century Gothic", 20, "bold"), bg="#2878B5", fg="white", command=lambda: operadores("/")).grid(row=4, column=3, sticky="nsew")


#Botones tercera fila
btn_4 = tk.Button(ventana, text="4", font=("Century Gothic", 20, "bold"), bg="#444444", fg="white", command=lambda: calculos(4)).grid(row=5, column=0, sticky="nsew")
btn_5 = tk.Button(ventana, text="5", font=("Century Gothic", 20, "bold"), bg="#444444", fg="white", command=lambda: calculos(5)).grid(row=5, column=1, sticky="nsew")
btn_6 = tk.Button(ventana, text="6", font=("Century Gothic", 20, "bold"), bg="#444444", fg="white", command=lambda: calculos(6)).grid(row=5, column=2, sticky="nsew")
btn_por = tk.Button(ventana, text="*", font=("Century Gothic", 20, "bold"), bg="#2878B5", fg="white", command=lambda: operadores("*")).grid(row=5, column=3, sticky="nsew")


#Botones cuarta fila
btn_1 = tk.Button(ventana, text="1", font=("Century Gothic", 20, "bold"), bg="#444444", fg="white", command=lambda: calculos(1)).grid(row=6, column=0, sticky="nsew")
btn_2 = tk.Button(ventana, text="2", font=("Century Gothic", 20, "bold"), bg="#444444", fg="white", command=lambda: calculos(2)).grid(row=6, column=1, sticky="nsew")
btn_3 = tk.Button(ventana, text="3", font=("Century Gothic", 20, "bold"), bg="#444444", fg="white", command=lambda: calculos(3)).grid(row=6, column=2, sticky="nsew")
btn_menos = tk.Button(ventana, text="-", font=("Century Gothic", 20, "bold"), bg="#2878B5", fg="white", command=lambda: operadores("-")).grid(row=6, column=3, sticky="nsew")


#Botones quinta fila
btn_0 = tk.Button(ventana, text="0", font=("Century Gothic", 20, "bold"), bg="#444444", fg="white", command=lambda: calculos(0)).grid(row=7, column=0, sticky="nsew")
btn_punto = tk.Button(ventana, text=".", font=("Century Gothic", 20, "bold"), bg="#444444", fg="white", command=lambda: operadores(".")).grid(row=7, column=1, sticky="nsew")
btn_igual = tk.Button(ventana, text="=", font=("Century Gothic", 20, "bold"), bg="#00AA66", fg="white", command=resultado).grid(row=7, column=2, sticky="nsew")
btn_mas = tk.Button(ventana, text="+", font=("Century Gothic", 20, "bold"), bg="#2878B5", fg="white", command=lambda: operadores("+")).grid(row=7, column=3, sticky="nsew")


for i in range(8): #Darle peso a las filas para que ocupen todo el espacio
    ventana.rowconfigure(i, weight=1)


for i in range(4): #Darle peso a las columnas para que ocupen todo el espacio
    ventana.columnconfigure(i, weight=1)


ventana.mainloop()