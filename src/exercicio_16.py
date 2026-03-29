def odd_numbers(n: int) -> list[int]:
    impares = []
    for i in range(1, n + 1):
        if i % 2 != 0:
            impares.append(i)
    return impares
