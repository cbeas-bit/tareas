import pandas as pd
import numpy as np

estudiantes = [
    { 'nombre': 'Ana', 'notas': [6.5, 7.0, 5.8] },
    { 'nombre': 'Luis', 'notas': [4.2, 5.1, 6.0] },
    { 'nombre': 'Sofía', 'notas': [3.9, 4.0, 4.5] },
    { 'nombre': 'Carlos', 'notas': [5.2, 6.1, 4.8] },
    { 'nombre': 'María', 'notas': [6.7, 5.9, 6.3] },
    { 'nombre': 'Javier', 'notas': [4.5, 4.8, 5.0] },
    { 'nombre': 'Lucía', 'notas': [5.9, 6.2, 6.0] },
    { 'nombre': 'Pedro', 'notas': [3.8, 4.1, 4.0] },
    { 'nombre': 'Elena', 'notas': [6.0, 5.7, 6.5] },
    { 'nombre': 'Raúl', 'notas': [4.3, 4.9, 5.2] },
    { 'nombre': 'Valeria', 'notas': [5.5, 6.0, 5.8] },
    { 'nombre': 'Miguel', 'notas': [4.0, 4.2, 4.5] },
    { 'nombre': 'Isabel', 'notas': [6.1, 6.3, 6.7] },
    { 'nombre': 'Diego', 'notas': [5.0, 5.2, 5.5] },
    { 'nombre': 'Paula', 'notas': [4.7, 5.1, 5.3] },
    { 'nombre': 'Andrés', 'notas': [3.9, 4.0, 4.2] },
    { 'nombre': 'Sara', 'notas': [6.4, 6.6, 6.8] },
    { 'nombre': 'Fernando', 'notas': [5.3, 5.7, 5.9] },
    { 'nombre': 'Natalia', 'notas': [4.6, 4.8, 5.0] },
    { 'nombre': 'Alberto', 'notas': [5.8, 6.0, 6.2] },
    { 'nombre': 'Rocío', 'notas': [4.1, 4.3, 4.5] },
    { 'nombre': 'Iván', 'notas': [6.2, 6.4, 6.6] },
    { 'nombre': 'Patricia', 'notas': [5.4, 5.6, 5.8] },
    { 'nombre': 'Hugo', 'notas': [4.9, 5.1, 5.3] },
    { 'nombre': 'Carmen', 'notas': [6.0, 6.2, 6.4] },
    { 'nombre': 'Mario', 'notas': [4.4, 4.6, 4.8] },
    { 'nombre': 'Julia', 'notas': [5.7, 5.9, 6.1] },
    { 'nombre': 'Adrián', 'notas': [4.2, 4.4, 4.6] },
    { 'nombre': 'Marta', 'notas': [6.3, 6.5, 6.7] },
    { 'nombre': 'Esteban', 'notas': [5.1, 5.3, 5.5] },
    { 'nombre': 'Clara', 'notas': [4.8, 5.0, 5.2] },
    { 'nombre': 'Gabriel', 'notas': [6.5, 6.7, 6.9] }
]
df_estudiantes = pd.DataFrame(estudiantes)
                                                    #.apply(promedio)
df_estudiantes['promedio'] = df_estudiantes['notas'].apply(lambda notas: sum(notas) / len(notas))
promedio_mas_alto = max(df_estudiantes['promedio'])
promedio_mas_bajo = min(df_estudiantes['promedio'])

print(f"el promedio mas alto es : {promedio_mas_alto}")
print(f"el promedio mas bajo es : {promedio_mas_bajo}")



