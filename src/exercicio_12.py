def add_guests(
    guests: list[str],
    new_guests: list[str]
) -> list[str]:

    list_final = guests

    for adicionar in (new_guests):
        list_final.append(adicionar)
        
    return list_final
