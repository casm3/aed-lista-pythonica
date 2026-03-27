def generate_numbers(n: int) -> list[int]:
    lista = []
    contador = 1
    for i in range(1, n+1):
        lista.append(contador)
        contador += 1
    return lista

    """
    Gera uma lista de números de 1 até n.

    Args:
        n (int): limite superior

    Returns:
        list[int]: lista [1, 2, ..., n]
    """
    pass
