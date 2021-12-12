def ajedrez_partida():
    tablero_inicial=[
    ["♜", "♞", "♝", "♛", "♚","♝","♞", "♜"], 
    ["♟", "♟", "♟", "♟", "♟","♟","♟","♟" ],
    ["", "", "", "", "", "", "", "", ""], 
    [" ", " ", "", "", "", "", "", "", ""], 
    ["", "", "", "", "", "", "", "", ""], 
    ["♙","♙","♙","♙","♙","♙","♙","♙"], 
    ["♖","♘","♗","♕","♔","♗","♘","♖"]
    ]
    for i in tablero_inicial:
        print(" ".join(i))















    tablero = []
    movimiento =  0
    while True: #Creo el bucle para preguntar si quiere hacer más movimientos el jugador
        continuar = input("¿Deseas hacer otro movimiento? si o no ")
        if continuar != "si":
            break
        else:
            fila_origen = int(input("Introduce la fila de la pieza a mover: "))
            columna_origen = int(input("Introduce la columna de la pieza a mover: "))
            print (f"La pieza seleccionada es: {tuple}")
            if fila_origen and columna_origen == "♜" or "♞" or "♝" or "♛" or "♚" or "♟" or "♙" or "♖" or "♘" or "♗" or "♕" or "♔":
                print ("Hay ficha")
                fila_destino = int(input("Introduce la fila de destino: "))
                columna_destino = int(input("Introduce la columna de destino: "))
            else:
                print("No hay ficha, seleccione otro movimiento")
                break
            fila_destino.append(fila_origen)
            columna_destino.append(columna_origen)
            fila_origen.pop
            columna_origen.pop
            movimiento += 1
            for i in tablero: # Con esto convierto las listas en una cadena formada por los elementos de la lista.
                print(" ".join(i))
            print(f"Llevas {movimiento} movimientos")
ajedrez_partida()
