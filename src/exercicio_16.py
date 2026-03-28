def odd_numbers(n: int) -> list[int]:
    i = 0
    numbers = []

    while i <= n:
        if i % 2 != 0:
            numbers.append(i)
        i += 1
    
    return numbers