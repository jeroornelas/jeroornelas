import tkinter as tk
from tkinter import messagebox
ventana = tk.Tk()
ventana.title("Mi acuario")
ventana.geometry("500x360")

#LIENZO Y FONDO
lienzo = tk.Canvas(ventana,width=500,height=320, bg="Sky blue")
lienzo.create_rectangle(0,280,500,320, fill="Wheat",outline="Wheat")
lienzo.create_oval(150,265,200,295,fill="Gray",outline="Gray")
lienzo.create_oval(185,270,225,295,fill="light gray",outline="light gray")
lienzo.create_text(390,300,text="Mi acuario", font=("Arial",18),fill="Saddle brown")
lienzo.pack()


cont_pez = 0
cont_alga = 0
#Funciones
#CONTADOR

def actualizar():
    global cont_pez
    contador.config(text=f"Peces: {cont_pez}  Algas: {cont_alga}")
    

contador = tk.Label(ventana, text="Peces: 0   Algas: 0")
contador.pack(padx=20, side="right")

def dibujar_pez():
    global cont_pez
    
    if cont_pez == 0:
        lienzo.create_oval(70,65,130,95, fill="Orange", outline="Orange", tag="P1")
        lienzo.create_oval(80,75,85,80, fill="Black", tag="P1") #10 +, 45 y 15 -
        lienzo.create_polygon(130,80,150,65,150,95, fill="Orange", outline="Orange", tag="P1") #60+,15+   ,20+,30-    ,igual y 30+
        cont_pez = cont_pez + 1

    elif cont_pez == 1:
        lienzo.create_oval(300,115,360,145, fill="Yellow", outline="Yellow", tag="P1")
        lienzo.create_oval(310,125,315,130, fill="Black", tag="P1") #10 +, 45 y 15 -
        lienzo.create_polygon(360,130,380,115,380,145, fill="Yellow", outline="Yellow", tag="P1")#60+,15+   ,20+,30-    ,igual y 30+
        cont_pez = cont_pez + 1

    elif cont_pez == 2:
        lienzo.create_oval(140,185,200,215, fill="Coral", outline="Coral", tag="P1")
        lienzo.create_oval(150,195,155,200, fill="Black", tag="P1") #10 +, 45 y 15 -
        lienzo.create_polygon(200,200,220,185,220,215, fill="Coral", outline="Coral", tag="P1")#60+,15+   ,20+,30-    ,igual y 30+
        cont_pez = cont_pez + 1

    elif cont_pez == 3:
        lienzo.create_oval(370,215,430,245, fill="Pink", outline="Pink", tag="P1")
        lienzo.create_oval(380,225,385,230, fill="Black", tag="P1") #10 +, 45 y 15 -
        lienzo.create_polygon(430,230,450,215,450,245, fill="Pink", outline="Pink", tag="P1")#60+,15+   ,20+,30-    ,igual y 30+
        cont_pez = cont_pez + 1

    elif cont_pez == 4:
        lienzo.create_oval(180,55,240,85, fill="Light green", outline="Light green", tag="P1")
        lienzo.create_oval(190,65,195,70, fill="Black", tag="P1") #10 +, 45 y 15 -
        lienzo.create_polygon(240,70,260,55,260,85, fill="Light green", outline="Light green", tag="P1")#60+,15+   ,20+,30-    ,igual y 30+
        cont_pez = cont_pez + 1

    else:
        messagebox.showinfo("Acuario lleno", "Ya no caben más peces")

def dibujar_alga():
    global cont_alga

    if cont_alga == 0:
         lienzo.create_polygon(20,280,30,230,40,280, fill="Light green", outline="Light green", tag="A1")
         lienzo.create_polygon(30,280,45,245,58,280, fill="Green", outline="Green", tag="A1")
         cont_alga = cont_alga + 1

    elif cont_alga == 1:
         lienzo.create_polygon(110,280,120,230,130,280, fill="Light green", outline="Light green", tag="A1")
         lienzo.create_polygon(120,280,135,245,148,280, fill="Green", outline="Green", tag="A1")
         cont_alga = cont_alga + 1
        
    elif cont_alga == 2:
         lienzo.create_polygon(230,280,240,230,250,280, fill="Light green", outline="Light green", tag="A1")
         lienzo.create_polygon(240,280,255,245,268,280, fill="Green", outline="Green", tag="A1")
         cont_alga = cont_alga + 1

    elif cont_alga == 3:
         lienzo.create_polygon(300,280,310,230,320,280, fill="Light green", outline="Light green", tag="A1")
         lienzo.create_polygon(310,280,325,245,338,280, fill="Green", outline="Green", tag="A1")
         cont_alga = cont_alga + 1

    elif cont_alga == 4:
         lienzo.create_polygon(460,280,470,230,480,280, fill="Light green", outline="Light green", tag="A1")
         lienzo.create_polygon(470,280,485,245,498,280, fill="Green", outline="Green", tag="A1")
         cont_alga = cont_alga + 1
    else:
        pass

def borrar():
    global cont_pez, cont_alga
    lienzo.delete("P1", "A1")
    cont_alga = 0
    cont_pez = 0
    contador.config(text=f"Peces: {cont_pez}  Algas: {cont_alga}")
#BOTONES EN VENTANA
peces = tk.Button(ventana, text="Pez", command=lambda:(dibujar_pez(), actualizar()))
peces.pack(padx=20,side="left")
alga = tk.Button(ventana, text="Alga", command=lambda:(dibujar_alga(), actualizar()))
alga.pack(padx=20,side="left")
vaciar = tk.Button(ventana, text="Vaciar", command=lambda:(borrar(), actualizar()))
vaciar.pack(padx=20,side="left")


ventana.mainloop()
