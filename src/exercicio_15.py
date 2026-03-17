def sum_numbers(n: int) -> int:
    """
    Calcula a soma dos números de 1 até n.

    Args:
        n (int): limite superior

    Returns:
        int: soma total
    """
    return sum([num for num in range(1, n+1)])
