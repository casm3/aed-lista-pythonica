def modify_guest_list(convidados, nome_antigo, nome_novo):
    posicao = convidados.index(nome_antigo)
    convidados[posicao] = nome_novo
    convidados.append(nome_novo)
    return convidados