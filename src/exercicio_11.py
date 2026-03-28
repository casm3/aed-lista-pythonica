def modify_guest_list(guests: list[str],unavailable: str,new_guest: str ) -> list[str]:
    return [guests.replace(unavailable, new_guest) for guests in guests]
