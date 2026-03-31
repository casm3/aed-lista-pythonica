def shrink_guest_list(guests: list[str]) -> list[str]:
    """
    Reduz a lista para apenas dois convidados.

    Args:
        guests (list[str]): lista original

    Returns:
        list[str]: lista com apenas dois elementos
    """
    shrink_guest_list = guests[:2]
    return shrink_guest_list
