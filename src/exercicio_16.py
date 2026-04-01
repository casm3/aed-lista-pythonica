def odd_numbers(n: int) -> list[int]:
    nImpares = []
    for i in range(1, n+1):
        if i % 2 != 0:
            nImpares.append(i)
    return nImpares