# -*- coding: utf-8 -*-
# fase5_busca.py — Fase 5: o laço while que repete até chegar ao objetivo.
from mapa import mapa_romenia, heuristica_bucareste


# A fronteira começa com a origem; explorados registra cidades já expandidas.
# O while repete o ciclo completo até achar o destino ou esvaziar a fronteira.
def busca_a_estrela(inicio, objetivo):
    """Devolve (caminho, custo) ou (None, infinito) se não houver rota."""
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    while fronteira:
        # A ordenação faz pop(0) retirar o nó com menor f(n) = g(n) + h(n).
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        # Testamos o objetivo quando o nó é retirado, não quando é criado:
        # assim uma rota provisória mais cara não encerra a busca cedo demais.
        if cidade_atual == objetivo:
            return caminho, g_atual

        # Uma cidade pode aparecer mais de uma vez na fronteira. Se já foi
        # expandida, descartamos esta cópia; caso contrário, registramos agora.
        if cidade_atual in explorados:
            continue
        explorados.add(cidade_atual)

        # Para cada vizinho ainda não explorado, calculamos novo g e novo f e
        # guardamos também o caminho completo para devolver a resposta depois.
        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica_bucareste[vizinho]
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    return None, float('inf')


if __name__ == '__main__':
    caminho, custo = busca_a_estrela('Arad', 'Bucharest')
    if caminho:
        print('Caminho:', ' -> '.join(caminho))
        print('Custo :', custo, 'km')
        print('Passos :', len(caminho) - 1, 'estradas')
    else:
        print('Não foi possível encontrar um caminho.')
