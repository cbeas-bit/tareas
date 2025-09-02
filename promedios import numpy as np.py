import numpy as np
notas = np.array([4.5, 6.2, 3.9, 7.0, 5.5, 2.1])
#promedio, desviacion estandar, nota maxima, nota minima

print("promedio =", notas.mean())
print("nota_maxima =", notas.max())
print("nota_minima =", notas.min())
print("desviacion_estandar =", notas.std())

pre_aprovados = notas >= 4.0
notas_aprobados = notas[pre_aprovados]

print("todas las notas son: ", notas)
print("las notas de los aprobados son :", notas_aprobados)