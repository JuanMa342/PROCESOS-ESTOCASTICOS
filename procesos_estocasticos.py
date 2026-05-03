import numpy as np

print('''Vamos a realizar un problema de una Cadena de Markov. Supongamos que tenemos un 
cliente en un banco que tiene 2 estados posibles en lo que puede estar en cualquier día teniendo saldo 
positivo ó teniendo saldo negativo, y que cada día el estado del cliente puede cambiar de acuerdo con las 
siguientes probabilidades, si el cliente tiene saldo positivo la probabilidd de que mantenga un saldo positivo mañana es 
del 80% y la probabilidad de que tenga saldo negativo es del 20%, y si tiene saldo negativo la probabilidad de que 
mantenga el saldo negativo mañana es del 70%, y la probabilidad de que pase a tener el saldo positivo mañana es del 
30%. Entonces vamos a calcular la distribución de estados después de 2 días dado que hoy el cliente tiene saldo 
positivo y la probabilidad de que el cliente tenga saldo negativo después de 2 días.

Primero vamos a definir los estados y la matriz de transición dado que la Cadena de Markov es un 
modelo de Proceso Estocástico donde la probabilidad de estar en un estado depende únicamente del estado 
anterior.
      
La Matriz de Transición lo que va a hacer es va a darme las probabilidades de moverme de un estado a otro. 

Esto es muy útil, por ejemplo, para analizar el riesgo de morosidad en los pagos de las personas.
''')

# Voy a definir la Matriz de Transición "P" donde ubicamos todas las probabilidades que el problema plantea
P = np.array([[0.8,0.2],
              [0.3,0.7]])

# Definimos el estado inicial con un vector, donde el cliente comienza con el saldo positivo
estado_inicial = np.array([1,0])

# Calculamos la distribución de estados después de 2 días
estado_dia_1 = np.dot(estado_inicial,P)
estado_dia_2 = np.dot(estado_dia_1,P)
print(estado_dia_2)

# Ahora vamos a calcular la probabilidad de que el cliente tenga saldo negativo después de 2 días
# Oséa el segundo valor en el vector de estados después de 2 días
P_saldo_negativo_dia_2 = estado_dia_2[1]
print(P_saldo_negativo_dia_2)