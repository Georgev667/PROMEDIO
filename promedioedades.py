def CalcularPromedioDeEdad():
    for i=1 range(1, 6):
        Cantidad_Alumnos=int(input("Ingrese la cantidad de alumnos: ")) 
        Suma_Edad=0
        for i in range(1, Cantidad_Alumnos + 1):
            Edad=float(input("Ingrese la edad del alumno: "))
            Suma_Edad += Edad
        
        
        Promedio_Edad=Suma_Edad / Cantidad_Alumnos

CalcularPromedioDeEdad()