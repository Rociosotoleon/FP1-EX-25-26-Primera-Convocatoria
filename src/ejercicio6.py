def limpiar_lineas_tetris(tablero: list[list[bool]]) -> int:
    """
    Analiza el tablero de Tetris, cuenta las líneas completas, las elimina
    y añade nuevas líneas vacías en la parte superior.

    Parámetros:
    tablero (list[list[bool]]): lista de filas, cada una de las cuales es una lista de celdas,
                                donde True indica una celda ocupada y False una vacía.
    Devuelve:
    int: Número de líneas completas eliminadas.
    """
    
    #for i in range(len(tablero) -1, -1, -1):
        #for j in range(len(tablero[0])):
            #if tablero[i][j] == True
            