def format_name(name: str) -> tuple[str, str, str]:
    
    lower_name = name.lower()
    upper_name = name.upper()
    capitalize_name = name.capitalize()
    tuple_name = (lower_name, upper_name, capitalize_name)
    return tuple_name
    
