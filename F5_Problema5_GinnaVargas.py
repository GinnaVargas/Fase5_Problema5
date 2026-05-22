# Estudiante: Ginna Lizeth Vargas Estupiñán
# Grupo:213022
# Programa: Ingeniería de Sistemas
# Código Fuente: Autoría propia


# PROBLEMA 5: 

# Una matriz registra las horas trabajadas por un equipo
# durante la semana: [Nombre del Recurso, Lunes, Martes, ..., Viernes].

# Necesitas calcular el total de horas semanales por persona y señalar si
# alguien excedió las horas estándar.

# Requisitos de Desarrollo

# •	Matriz: Crear una matriz con 4 recursos y horas trabajadas por día (valores numéricos).

# •	Módulos: Se requiere un módulo (función) para calcular la suma total de horas semanales por recurso y clasificar su jornada.

# •	Lógica de Negocio:
# Calcular la suma de horas para cada recurso.
# Clasificar la jornada como "Sobretiempo" si el total de horas es mayor al umbral de 40 horas.
# Clasificar como "Horario Estándar" o inferior si no excede el umbral.

# •	Salida: Imprimir el nombre de cada recurso, su total de horas semanales y la clasificación de su jornada.


# 1. DATOS INICIALES (MATRIZ): Manualmente se ingresan los nombres de las personas y las horas diarias

def procesar_jornada_recurso(horas_diarias):
    """
    Función que recibe una lista con las horas diarias trabajadas de un recurso,
    calcula el total de horas semanales y clasifica la jornada laboral.
    """
    # Lógica de Negocio: Calcular la suma exacta de la lista de horas
    total_horas = sum(horas_diarias)
    
    # Lógica de Negocio: Clasificar la jornada según el umbral de 40 horas
    if total_horas > 40:
        clasificacion = "⚠️ SOBRETIEMPO"
    else:
        clasificacion = "✅ Horario Estándar"
        
    return total_horas, clasificacion

# 2. MÓDULOS (FUNCIÓN PARA CÁLCULO Y CLASIFICACIÓN)

def registrar_y_evaluar_equipo():
    """
    Función principal que solicita los datos por teclado para 4 recursos,
    construye la matriz dinámicamente y genera el reporte con alertas.
    """
    matriz_horas = [] # Matriz vacía que se llenará con los datos del usuario
    limite_recursos = 4
    dias_semana = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
    
    print("==========================================================")
    print("   SISTEMA DE REGISTRO DE HORAS LABORALES - UNAD")
    print("==========================================================")
    print(f"Por favor, ingrese los datos de los {limite_recursos} recursos.\n")
    
    # Ciclo para capturar los datos de los 4 recursos
    for i in range(1, limite_recursos + 1):
        print(f"Datos del Recurso #{i}")
        nombre = input(f"Nombre del recurso {i}: ").strip()
        
        horas_recurso = []
        # Ciclo para pedir las horas de cada día de la semana
        for dia in dias_semana:
            while True:
                try:
                    horas = float(input(f"  Horas trabajadas el {dia}: "))
                    if horas >= 0:
                        horas_recurso.append(horas)
                        break
                    else:
                        print("❌ Las horas no pueden ser negativas. Intente de nuevo.")
                except ValueError:
                    print("❌ Entrada inválida. Por favor, ingrese un número.")
        
        # Guardamos la fila en la matriz: [Nombre, Lu, Ma, Mi, Ju, Vi]
        fila_recurso = [nombre] + horas_recurso
        matriz_horas.append(fila_recurso)
        print("-" * 40)

# 3. PROCESAMIENTO Y SALIDA (REQUISITO: IMPRIMIR INFORME)
    print("\n" * 2)
    print("__________________________________________________________________________")
    print("                    INFORME DE JORNADAS LABORALES                         ")
    print("__________________________________________________________________________")
    print(f"{'Nombre del Recurso':<22} | {'Total Horas':<12} | {'Estado / Alerta':<18}")
    print("__________________________________________________________________________")
    
    # Recorrer la matriz construida para calcular y mostrar resultados
    for recurso in matriz_horas:
        nombre_empleado = recurso[0]
        horas_semanales = recurso[1:] # Extrae solo los números de las horas
        
        # Llamado al módulo de cálculo pasándole la lista de horas
        total_calculado, alerta_jornada = procesar_jornada_recurso(horas_semanales)
        
        # Salida: Imprimir la fila con su respectiva alerta
        print(f"{nombre_empleado:<22} | {total_calculado:<12.1f} | {alerta_jornada:<18}")
        
    print("__________________________________________________________________________")

# EJECUCIÓN DEL PROGRAMA
if __name__ == "__main__":
    registrar_y_evaluar_equipo()