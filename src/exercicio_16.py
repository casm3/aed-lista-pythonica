def odd_numbers(n: int) -> list[int]:
    ímpares = []
    for i in range(1, n+1):
        if i == 1 or i % 2 != 0:
            ímpares.append(i)

    return ímpares


    """
    Retorna os números ímpares de 1 até n.

    Args:
        n (int): limite superior

    Returns:
        list[int]: lista de números ímpares
    """
    pass
