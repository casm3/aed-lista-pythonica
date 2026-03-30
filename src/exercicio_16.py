def odd_numbers(n: int) -> list[int]:
   
    guests = []
    for inserir in range(1 , n+1):
        if inserir %2 == 1:
            guests.append(inserir)
    return guests