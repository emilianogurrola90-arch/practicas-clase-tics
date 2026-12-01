#Proyecto Modelorama

#Mis listas
#Requisito: Usar 4 listas y Total para contar
Nombres=[]
Precios=[]
Cantidades=[]
Categorias=[]
Total=0

#Menu
#Requisito: Menu con while True que solo se cierra con 10
while True:
    print("MODELORAMA")
    print("1. Agregar producto")
    print("2. Ver productos")
    print("3. Buscar producto")
    print("4. Modificar producto")
    print("5. Eliminar producto")
    print("6. Contar productos")
    print("7. Ordenar productos")
    print("8. Buscar por categoria")
    print("9. Reporte general")
    print("10. Salir")
    opcion=input("Elige una opcion:")

    #Requisito: Agregar producto y guardarlo en las 4 listas
    if opcion=="1":
        Nombre=input("ingresa el nombre:")
        Precio=float(input("ingresa el precio:"))
        Cantidad=int(input("ingresa la cantidad:"))
        Categoria=input("ingresa la categoria:")
        Nombres.append(Nombre)
        Precios.append(Precio)
        Cantidades.append(Cantidad)
        Categorias.append(Categoria)
        Total=Total+1
        print("Producto agregado")

    #Requisito: Ver todos los productos con while y solo i
    elif opcion=="2":
        if Total==0:
            print("No hay productos")
        else:
            i=0
            while i<Total:
                print(i+1,Nombres[i],Precios[i],"Cantidad:",Cantidades[i],Categorias[i])
                i=i+1

    #Requisito: Buscar un producto por nombre y mostrar sus datos
    elif opcion=="3":
        Buscar=input("que producto buscas:")
        if Buscar in Nombres:
            i=0
            while i<Total:
                if Nombres[i]==Buscar:
                    print(Nombres[i],Precios[i],"Cantidad:",Cantidades[i],Categorias[i])
                    i=Total
                else:
                    i=i+1
        else:
            print("No esta")

    #Requisito: Modificar nombre, precio, cantidad y categoria
    elif opcion=="4":
        Buscar=input("que producto quieres modificar:")
        if Buscar in Nombres:
            i=0
            while i<Total:
                if Nombres[i]==Buscar:
                    Nombres[i]=input("ingresa el nuevo nombre:")
                    Precios[i]=float(input("ingresa el nuevo precio:"))
                    Cantidades[i]=int(input("ingresa la nueva cantidad:"))
                    Categorias[i]=input("ingresa la nueva categoria:")
                    print("Producto modificado")
                    i=Total
                else:
                    i=i+1
        else:
            print("No esta")

    #Requisito: Eliminar un producto de las 4 listas y bajar Total
    elif opcion=="5":
        Buscar=input("que producto quieres eliminar:")
        if Buscar in Nombres:
            i=0
            while i<Total:
                if Nombres[i]==Buscar:
                    Nombres.pop(i)
                    Precios.pop(i)
                    Cantidades.pop(i)
                    Categorias.pop(i)
                    Total=Total-1
                    print("Producto eliminado")
                    i=Total
                else:
                    i=i+1
        else:
            print("No esta")

    #Requisito: Contar cuantos productos hay
    elif opcion=="6":
        print("Total de productos:",Total)

    #Requisito: Ordenar productos por nombre, si uno es mayor se cambian
    elif opcion=="7":
        i=0
        while i<Total-1:
            if Nombres[i]>Nombres[i+1]:
                Nombres[i],Nombres[i+1]=Nombres[i+1],Nombres[i]
                Precios[i],Precios[i+1]=Precios[i+1],Precios[i]
                Cantidades[i],Cantidades[i+1]=Cantidades[i+1],Cantidades[i]
                Categorias[i],Categorias[i+1]=Categorias[i+1],Categorias[i]
                i=0
            else:
                i=i+1
        print("Ya esta ordenado")
        print(Nombres)

    #Requisito: Buscar productos por categoria y mostrarlos
    elif opcion=="8":
        Buscar=input("que categoria buscas:")
        i=0
        while i<Total:
            if Categorias[i]==Buscar:
                print(Nombres[i],Precios[i],"Cantidad:",Cantidades[i])
            i=i+1

    #Requisito: Reporte general con total y valor total del inventario
    elif opcion=="9":
        print("Reporte general")
        print("Total de productos:",Total)
        Valor=0
        i=0
        while i<Total:
            print(Nombres[i],Precios[i],"Cantidad:",Cantidades[i],Categorias[i])
            Valor=Valor+Precios[i]*Cantidades[i]
            i=i+1
        print("Valor total:",Valor)

    #Requisito: Salir del sistema con break
    elif opcion=="10":
        print("Saliendo del sistema...")
        break

    else:
        print("Opcion no valida")