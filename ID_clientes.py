sesiones = [
    [101, 200, 15],
    [102, 45, 3],
    [103, 130, 5],
    [104, 190, 10],
    [105, 30, 1]
]

def calcular_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Compromiso Alto"
    elif duracion < 60 or clics < 3:
        return "Compromiso Bajo"
    else:
        return "Compromiso Medio" 


for i in sesiones:
    resultado = calcular_compromiso(i[1], i[2])
    print(f"Cliente ID: {i[0]}, Tiempo de sesión: {i[1]} segundos, Número de clics: {i[2]}, resultado: {resultado}")
