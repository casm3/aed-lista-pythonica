def modify_guest_list(
    guests: list[str],
    unavailable: str,
    new_guest: str
) -> list[str]:
    
    lista = guests
    pos = lista.index(unavailable) # pego o index do desistente pra depois colocar o novo cara no index do desistente
    lista[pos] = new_guest
    return lista
