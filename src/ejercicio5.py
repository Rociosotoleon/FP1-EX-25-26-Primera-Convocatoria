def comprueba_tablero_correcto(tablero: list[list[bool]]) -> bool:
    """
    Comprueba si el tablero de Tetris es correcto. Para ello debe cumplirse:
    - Que haya al menos 5 filas.
    - Que todas las filas tengan la misma longitud.
    - Que todas las filas estén compuestas únicamente por valores True y False.

    Parámetros:
    tablero (list[list[bool]]): lista de filas, cada una de las cuales es una lista de celdas,
                                donde True indica una celda ocupada y False una vacía.
    Devuelve:
    bool: True si el tablero es correcto, False en caso contrario.
    """
    if len(tablero) < 5:
        return False
    tamaño_filas = len(tablero[0])
    
    for i in range(len(tablero)):
        if len(tablero[i]) != tamaño_filas:
            return False
        for j in range(len(tablero[0])):
            if tablero[i][j] is not True and tablero[i][j] is not False:
                return False 
    return True 