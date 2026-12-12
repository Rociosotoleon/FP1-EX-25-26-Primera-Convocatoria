def aproxima_numero_e(iteraciones: int = 100) -> float:
    """
    Aproxima el valor de e utilizando la serie de Taylor. 
    La serie de Taylor para e es: e = 1 + 1/1! + 1/2! + 1/3! + ...

    Parámetros:
    iteraciones (int): Número de términos de la serie a sumar para la aproximación.

    Dvuelve:
    float: Aproximación del número e.
    """
    resultado = 1
    factorial = 1
    for i in range(1, iteraciones):
        factorial *= i
        resultado += (1 / factorial)
    return resultado 


