def greet_names(names: list[str]) -> list[str]:
    resposta = []

    for name in names:
        mensagem = f"Hello, {name}!"
        resposta.append(mensagem)

    return resposta