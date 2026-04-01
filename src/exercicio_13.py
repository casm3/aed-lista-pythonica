def shrink_guest_list(guests: list[str]) -> list[str]:
    while(True):
        if len(guests)==2:
            break
        else:
            guests.remove(guests[-1])
    return guests
    