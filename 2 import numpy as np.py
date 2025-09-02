import numpy as np
grados_c = np.array([0, 15, 25, 30, 100])
Fahrenheit = grados_c * (9/5) + 32
print(f"Fahrenheit : {Fahrenheit}")

matriz = np.arange(1, 10).reshape(3, 3)
print(f"matriz: {matriz}")

elemnto = matriz[1, 2]
print(f"elemnto : {elemnto}")

segunda_fila = matriz[1, :]
print(f"segunda fila : {segunda_fila}")

tercera_columna = matriz[:, 2]
print(f"tercera columma : {tercera_columna}")
