def ingresar_calificaciones():
    """Función para ingresar materias y calificaciones."""
    
    mensaje_materias = "📖 Introduzca la materia: "
    mensaje_calificaciones = "🔢 Introduzca la calificación: "
    mensaje_seguir = "❓ Desea agregar otra materia? (S/N): "
    mensaje_cancelar = "✅ Materias y calificaciones ingresadas correctamente"
    mensaje_respuesta_invalida = "❗ Por favor, conteste con un S para seguir, con un N para cancelar"
    mensaje_error = "❗ Por favor, introduzca una calificación de 0 a 10"

    materias = []
    calificaciones = []
    
    seguir = ["S", "s"]
    cancelar = ["N", "n"]
    
    while True:
        #Introducir materia
        materia = input(mensaje_materias)

        #Comprobar materias y calificaciones
        while True:
            try:
                calificacion = float(input(mensaje_calificaciones))
                if 0 <= calificacion <= 10:
                    materias.append(materia)
                    calificaciones.append(calificacion)
                    break
                else:
                    print(mensaje_error)
            except ValueError:
                print(mensaje_error)
                
        while True:
            #Preguntar si quiere seguir o no
            respuesta = input(mensaje_seguir)
            if respuesta in cancelar:
                print(mensaje_cancelar)
                return materias, calificaciones
            elif respuesta in seguir:
                break 
            else:
                print(mensaje_respuesta_invalida)
    print()

def calcular_promedio(calificaciones):
    """Calcula promedio de todas las notas,
    ingresadas en la función ingresas_calificaciones()"""

    if len(calificaciones) == 0:
        print("❗No se puede calcular el promedio. No se ha ingresado ninguna materia")
        return None
        
    promedio = sum(calificaciones) / len(calificaciones)
    print(f"Su promedio en notas es: {promedio}")
    return promedio

def determinar_estado(materias, calificaciones, umbral=5):
    """Determina qué materias están aprobadas y reprobadas según un umbral definido (5.0)"""
    aprobadas = []
    reprobadas = []
    mensaje_reprobadas = "😢 Algunas materias no están aprobadas."
    mensaje_sin_reprobadas = "😎 ¡Enhorabuena! No hay materias reprobadas."

    for materia, calificacion in zip(materias, calificaciones):
        if calificacion >= umbral:
            aprobadas.append((materia, calificacion))
        else:
            reprobadas.append((materia, calificacion))
            
    if len(reprobadas) == 0:
        print(mensaje_sin_reprobadas)
        print(f"Materias aprobadas son: {aprobadas}")
    else:
        print(mensaje_reprobadas)
        print(f"Materias aprobadas son: {aprobadas}")
        print(f"Materias reprobadas son: {reprobadas}")

    return aprobadas, reprobadas

def encontrar_extremos(calificaciones):
    """"Encuentra el índice de la calificación más alta y el índice de la más baja
    en la lista de calificaciones"""
    
    if len(calificaciones) == 0:
        print("❗No se pueden calcular los extremos. No se ha ingresado ninguna calificación.")
        return None
    
    nota_min = min(calificaciones)
    index_nota_min = calificaciones.index(nota_min)
    nota_max = max(calificaciones)
    index_nota_max = calificaciones.index(nota_max)
    print(f"Nota mínima: {nota_min} (índice {index_nota_min})")
    print(f"Nota máxima: {nota_max} (índice {index_nota_max})")

def main():
    materias, calificaciones = ingresar_calificaciones()
    
    if len(materias) == 0 or len(calificaciones) == 0:
        print("No se ingresaron materias o calificaciones. Fin del programa.")
        return None
    
    print("Materias:", materias)
    print("Calificaciones:", calificaciones)
    print()
    calcular_promedio(calificaciones)
    print()
    determinar_estado(materias, calificaciones)
    print()
    encontrar_extremos(calificaciones)
    
    print("\nGracias por usar la calculadora de promedios. ¡Hasta luego!👋")

if __name__ == "__main__":
    main() 