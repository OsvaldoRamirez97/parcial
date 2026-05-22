temperaturas = [18, 22, 25, 20, 21]
umbral = 20

#Parametros formales 
def temperatura_media_alta(temperaturas: list, umbral: int) -> bool :
    suma_de_temperaturas = 0
    for i in range(len(temperaturas)):
        suma_de_temperaturas += temperaturas[i]
    
    print(suma_de_temperaturas)
    promedio = suma_de_temperaturas / len(temperaturas)
    print(promedio)

    return umbral < promedio

#Invocacion // Parametros acutales 'temperaturas', 'umbral'
temperatura_media_alta(temperaturas, umbral)