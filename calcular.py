import pandas as pd
from figuras import rectangulo, triangulo, circulo  


df = pd.read_csv("figuras.csv")
print("El archivo ha sido leido")


for index, row in df.iterrows():
    figura = row['FIGURA'].strip().lower()  
    m1 = row['MEDIDA1']
    m2 = row['MEDIDA2']

    print(f"\nFila {index}: FIGURA={row['FIGURA']}, MEDIDA1={m1}, MEDIDA2={m2}")

    
    if figura == "r":
        area, perimetro = rectangulo(m1, m2)
    elif figura == "t":
        area, perimetro = triangulo(m1, m2)
    elif figura == "c":
        area, perimetro = circulo(m1)  
    else:
        print("Figura no reconocida, no se puede calcular.")
        continue

   
    print(f"➡ Área: {area}")
    print(f"➡ Perímetro: {perimetro}")

