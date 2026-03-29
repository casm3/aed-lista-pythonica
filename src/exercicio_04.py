def format_name(name: str) -> tuple[str, str, str]:
    """
    Retorna o nome em diferentes formatos.

    Args:
        name (str): nome de entrada

    Returns:
        tuple[str, str, str]: (lowercase, uppercase, titlecase)
    """
    minusculo = name.lower()
    maiusculo = name.upper()
    titulo = name.title()

    return (minusculo, maiusculo, titulo)
