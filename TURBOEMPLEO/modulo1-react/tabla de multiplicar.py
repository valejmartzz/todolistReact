
#tablas de multiplicar del 2 al 9
for numero in range(2,10): # 2 hasta 9
    print(f"tabla del {numero}")
    for multiplicador in range(1,10): # 1
        resultado = numero * multiplicador
        print(f"{numero} x {multiplicador}= {resultado}")
        print()#linea en blanco entre tablas
        