def sum_numbers(n: int) -> int:
 
    guests = []
    for inserir in range(1 , n+1):
        guests.append(inserir)

    return sum(guests)