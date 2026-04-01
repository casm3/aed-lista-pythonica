def format_name(name: str) -> tuple[str, str, str]:
    nome_minusc = name.lower()
    nome_maiusc = name.upper()
    nome_capi = name.capitalize()

    resultado =(nome_minusc, nome_maiusc, nome_capi)

    return resultado