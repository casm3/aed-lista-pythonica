def modify_guest_list(
    guests: list[str],
    unavailable: str,
    new_guest: str
) -> list[str]:
    for i in range(len(guests)):
        if guests[i] == unavailable:
            guests[i] = new_guest
    return guests
    