def odd_numbers(n: int) -> list[int]:
    resultado = []

    for i in range(1, n + 1):
        resto = i % 2
    
        if resto != 0:
            resultado.append(i)

    return resultado