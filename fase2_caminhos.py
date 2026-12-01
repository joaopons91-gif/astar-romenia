# -*- coding: utf-8 -*-
# fase2_caminhos.py — Fase 2: custo de um caminho e valores g, h e f.
from mapa import mapa_romenia, heuristica_bucareste


# Procura uma estrada específica na lista da cidade de origem. None significa
# que a ligação direta não existe; assim a chamada não inventa um custo.
def custo_da_estrada(origem, destino):
    """Devolve o custo da estrada origem -> destino, ou None se não existir."""
    for vizinho, custo in mapa_romenia[origem]:
        if vizinho == destino:
            return custo
    return None


def custo_do_caminho(caminho):
    """Recebe uma lista de cidades e devolve a soma das estradas, em km."""
    total = 0
    # Cada par consecutivo forma uma estrada. O -1 evita tentar acessar uma
    # cidade depois da última posição.
    for i in range(len(caminho) - 1):
        custo = custo_da_estrada(caminho[i], caminho[i + 1])
        # Interrompe com uma mensagem clara caso a lista informada não seja
        # um caminho válido no mapa.
        if custo is None:
            raise ValueError(f'Não existe estrada entre {caminho[i]} e {caminho[i + 1]}')
        # Acumulador: soma cada custo ao total das estradas anteriores.
        total = total + custo
    return total


def mostrar_g_h_f(caminho):
    """Imprime g (custo percorrido), h (estimativa) e f = g + h."""
    # Para cada cidade, g vem do prefixo do caminho; h vem do dicionário de
    # heurísticas; f é a soma usada para comparar alternativas.
    print(f' {"cidade":<15} {"g(n)":>5} {"h(n)":>5} {"f(n)":>5}')
    for i in range(len(caminho)):
        cidade = caminho[i]
        g = custo_do_caminho(caminho[:i + 1])
        h = heuristica_bucareste[cidade]
        f = g + h
        print(f' {cidade:<15} {g:>5} {h:>5} {f:>5}')


if __name__ == '__main__':
    # Este bloco roda só quando o arquivo é executado diretamente, não quando
    # outra fase importa suas funções.
    print('Arad -> Sibiu custa', custo_da_estrada('Arad', 'Sibiu'), 'km')
    print('Arad -> Bucharest custa', custo_da_estrada('Arad', 'Bucharest'),
          '(não existe estrada direta)')

    # Comparamos uma rota de 3 estradas (450 km) com outra de 4 (418 km):
    # menos passos não garante menor distância.
    por_fagaras = ['Arad', 'Sibiu', 'Fagaras', 'Bucharest']
    por_pitesti = ['Arad', 'Sibiu', 'Rimnicu Vilcea', 'Pitesti', 'Bucharest']
    print()
    print('Caminho por Fagaras:', ' -> '.join(por_fagaras))
    print('   custo =', custo_do_caminho(por_fagaras), 'km')
    print('Caminho por Pitesti:', ' -> '.join(por_pitesti))
    print('   custo =', custo_do_caminho(por_pitesti), 'km')

    print()
    print('Valores ao longo do caminho por Fagaras:')
    mostrar_g_h_f(por_fagaras)
    print()
    print('Valores ao longo do caminho por Pitesti:')
    mostrar_g_h_f(por_pitesti)
