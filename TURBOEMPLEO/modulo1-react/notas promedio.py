suma= 0

for i in range (1,10):
    nota = float(input(f"ingrese la nota {i} :"))
    suma += nota
promedio = suma /10
print(f"el promedio de las 10 notas es :{promedio}")
