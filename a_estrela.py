# -*- coding: utf-8 -*-
# a_estrela.py — Fase 6: programa completo da busca A*.
# Rode com: python a_estrela.py
#
# f(n) = g(n) + h(n)
#   g(n): km já percorridos desde a origem até n (custo real)
#   h(n): km em linha reta de n até Bucareste (estimativa, heurística)
#   f(n): estimativa do custo total do caminho que passa por n

from mapa import mapa_romenia, heuristica_bucareste


# Converte os nós da fronteira em uma linha curta para acompanhar as escolhas
# da busca sem imprimir a tupla inteira e a lista completa de cada caminho.
def resumo_fronteira(fronteira):
    """Resume a fronteira como Cidade(f), separado por vírgulas."""
    return ', '.join(f'{cidade}({f})' for f, g, cidade, caminho in fronteira)


def busca_a_estrela(inicio, objetivo, grafo, heuristica, mostrar=True):
    """Busca A* em um grafo; devolve (caminho, custo) ou (None, infinito)."""
    # O nó guarda estimativa f, custo real g, cidade e caminho desde a origem.
    # explorados impede ciclos; iteracao conta quantas cidades saíram da fila.
    fronteira = [(heuristica[inicio], 0, inicio, [inicio])]
    explorados = set()
    iteracao = 0

    if mostrar:
        print(f'--- Busca A* de {inicio} para {objetivo} ---')

    while fronteira:
        # Retira o menor f. Quando mostrar=False, o algoritmo calcula igual,
        # mas não imprime o rastro de depuração.
        iteracao = iteracao + 1
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        if mostrar:
            print(f'{iteracao}. Expandindo: {cidade_atual} | '
                  f'g(n)={g_atual}, h(n)={heuristica[cidade_atual]} '
                  f'-> f(n)={f_atual}')

        # A* encerra quando o objetivo se torna o melhor nó disponível e sai
        # da fronteira; a rota e o custo g já estão completos nesse nó.
        if cidade_atual == objetivo:
            return caminho, g_atual

        if cidade_atual in explorados:
            continue
        explorados.add(cidade_atual)

        # grafo.get fornece [] se faltar a cidade. Cada vizinho gera um novo
        # nó; a lista caminho + [vizinho] não altera o caminho do nó atual.
        for vizinho, custo_estrada in grafo.get(cidade_atual, []):
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica[vizinho]
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

        if mostrar:
            fronteira.sort(key=lambda no: no[0])
            print('   fronteira:', resumo_fronteira(fronteira))

    return None, float('inf')


def main():
    # Executa Arad -> Bucharest com rastro e mostra o resultado completo.
    caminho, custo = busca_a_estrela('Arad', 'Bucharest',
                                     mapa_romenia, heuristica_bucareste)
    print()
    print('--- Resultado ---')
    if caminho:
        print('Caminho encontrado:', ' -> '.join(caminho))
        print(f'Custo real total: {custo} km em {len(caminho) - 1} passos')
    else:
        print('Não foi possível encontrar um caminho.')

    # Conferência pedida no roteiro: 418 km e quatro estradas, como no livro.
    if caminho and custo == 418 and len(caminho) - 1 == 4:
        print('Conferido: igual ao livro (418 km, 4 passos).')
    else:
        print('ATENÇÃO: o livro espera 418 km em 4 passos. Revise o código.')

    print()
    print('--- Outras origens (sem rastro) ---')
    # Reutiliza a mesma função em outras origens. mostrar=False deixa a saída
    # enxuta e demonstra que a função é geral, não fixa em Arad.
    for origem in ['Timisoara', 'Oradea', 'Craiova', 'Iasi']:
        caminho, custo = busca_a_estrela(origem, 'Bucharest', mapa_romenia,
                                         heuristica_bucareste, mostrar=False)
        if caminho:
            print(f'{origem:<10} {custo:>4} km ', ' -> '.join(caminho))
        else:
            print(f'{origem:<10} sem caminho')


if __name__ == '__main__':
    main()
