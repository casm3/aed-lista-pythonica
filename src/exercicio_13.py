def shrink_guest_list(guests: list[str]) -> list[str]:

    while(len(guests) > 2):
        guests.pop()
    return guests