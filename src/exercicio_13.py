def shrink_guest_list(guests: list[str]) -> list[str]:
    while len(guests) > 2:
        del guests[0]

    return guests



    """
    Reduz a lista para apenas dois convidados.

    Args:
        guests (list[str]): lista original

    Returns:
        list[str]: lista com apenas dois elementos
    """
    pass
