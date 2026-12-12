def expandir_cadena_incremental(texto: str) -> str:
    """
    Genera una cadena donde cada carácter original se repite tantas veces
    como indica su posición (índice + 1), siempre que no sea un espacio.
    Ejemplo: "abc d" -> "abbccc ddddd"
    
    Args:
        texto (str): La cadena base.
        
    Returns:
        str: La cadena expandida.
    """
    posicion = 1
    res = ""
    for c in texto:
        if c != " ":
            res += c*posicion 
            posicion += 1
        else:
            posicion += 1
            res += " "
    return res 