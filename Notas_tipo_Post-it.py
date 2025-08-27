import tkinter as tk


def agregar():
    titulo = titulo_entrada.get()
    contenido_new = contenido_entrada.get("1.0", "end-1c")
    
    
    
    if titulo != "":
        notas_guardadas.insert(tk.END,titulo)
        contenido_nota[titulo] = contenido_new
    else:
        if contenido_new != "":
            titulo_entrada.insert(0,"Pon un titulo!")
      
            
            
def eliminar():
    seleccion = notas_guardadas.curselection()
    if seleccion:
        notas_guardadas.delete(seleccion[0])
    
    
    
def limpiar():
    titulo_entrada.delete(0,tk.END)
    contenido_entrada.delete("1.0","end-1c")
    
    
    
def devolver(event):
    seleccion = notas_guardadas.curselection()
    if seleccion:
        titulo = notas_guardadas.get(seleccion[0])
        titulo_entrada.delete(0, tk.END)
        titulo_entrada.insert(0, titulo)
        contenido = contenido_nota[titulo]
        contenido_entrada.delete("1.0","end-1c")
        contenido_entrada.insert("1.0",contenido)
            
            
        
    


#Creamos la ventana principal
ventana = tk.Tk()
ventana.title("Notas")
ventana.geometry("500x600")
ventana.resizable("false","false")



#Creando el nombre
nombre = tk.Label(ventana, text="Notas Post-it", bg="light blue", font=("Arial",20))
nombre.pack(fill="x")

#frame de ingreso de nota
marco_ingreso_nota = tk.Frame(ventana,width=50,height=5)
marco_ingreso_nota.place(x=0,y=40)

#etiqueta del titulo
etiqueta_titulo_entrada = tk.Label(marco_ingreso_nota, text="Titulo:", font=("Arial",12),)
etiqueta_titulo_entrada.grid(row=0, column=0,padx=15)

#entrada del titulo de la nueva nota
titulo_entrada = tk.Entry(marco_ingreso_nota,width=50)
titulo_entrada.grid(row=0, column=1)


#etiqueta de contenido
etiqueta_contenido_entrada = tk.Label(marco_ingreso_nota,text="Contenido:",font=("Arial",12))
etiqueta_contenido_entrada.grid(row=1, column=0, padx=15)

#entrada del contenido a la nueva nota
contenido_entrada =tk.Text(marco_ingreso_nota,width=40,height=8)
contenido_entrada.grid(row=2,column=1,pady=2)

#boton de agregar nota
agregar_nota = tk.Button(ventana,text="Agregar Nota", font=("Arial",12), bg="light green",relief="solid", command=agregar)
agregar_nota.place(x=10,y=250)



#boton de eliminar nota
eliminar_nota = tk.Button(ventana,text="Eliminar Nota", font=("Arial",12), bg="lightcoral",relief="solid", command=eliminar)
eliminar_nota.place(x=200,y=250)


#boton de limpiar nota actual
limpiar_nota = tk.Button(ventana,text="Limpiar Nota", font=("Arial",12), bg="light grey",relief="solid", command=limpiar)
limpiar_nota.place(x=380,y=250)

#miden 107




#SEPARADOR
separador =tk.Label(ventana, text="-------------------------------Notas Guardadas-------------------------------",justify="center", font=("Arial",13))
separador.place(x=0,y=300)




#frame de las notas guardadas
marco_guardado = tk.Frame(ventana)
marco_guardado.place(x=0,y=320)


#lista de notas guardadas
notas_guardadas = tk.Listbox(marco_guardado, font=("Arial",12),width=52)
notas_guardadas.bind("<<ListboxSelect>>", devolver)
notas_guardadas.grid(row=1,column=0,padx=10,pady=15)

#lista para guardar el contenido de manera escondida
contenido_guardadas = tk.Listbox(marco_guardado, font=("Arial",12),width=52)
contenido_guardadas.grid(row=10,column=0,padx=10,pady=100)

#diccionario para guardar el contenido
contenido_nota = {}




ventana.mainloop()
