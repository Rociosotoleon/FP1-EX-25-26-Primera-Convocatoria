from datetime import date, timedelta 

def obtener_siguiente_lunes(fecha_referencia: date) -> date:
    """
    Dada una fecha, encuentra la fecha del próximo lunes.
    Si la fecha dada ya es lunes, devuelve el lunes de la semana siguiente.
    
    Args:
        fecha_referencia (date): Fecha desde la cual buscar.
        
    Returns:
        date: La fecha del próximo lunes.
    """
    if fecha_referencia.weekday() == 0:
        proximo_lunes = fecha_referencia + timedelta(days = 7)
        return proximo_lunes 
    else:
        while fecha_referencia.weekday() != 0:
            fecha_referencia = fecha_referencia + timedelta(days = 1)
        
        return fecha_referencia 
