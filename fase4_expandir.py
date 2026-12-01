# -*- coding: utf-8 -*-
# fase4_expandir.py — Fase 4: transformar a expansão em função.
from mapa import mapa_romenia, heuristica_bucareste


# Função só de apresentação: transforma cada nó em Cidade(f=...) para deixar
# a fronteira legível sem alterar os dados usados pela busca.
def mostrar_fronteira(fronteira):
    """Imprime cada nó da fronteira como Cidade(f=...)."""
    partes = []
    for f, g, cidade, caminho in fronteira:
        partes.append(f'{cidade}(f={f})')
    print('   fronteira:', ', '.join(partes))


def expandir(no, explorados):
    """Devolve os nós filhos, ignorando cidades já exploradas."""
    # Separa as quatro partes do nó atual e monta uma lista independente de
    # filhos para devolver à função chamadora.
    f_atual, g_atual, cidade_atual, caminho = no
    filhos = []
    for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
        # Não volta a cidades já expandidas; isso evita percorrer a mesma
        # estrada de ida e volta em ciclo.
        if vizinho in explorados:
            continue
        novo_g = g_atual + custo_estrada
        novo_f = novo_g + heuristica_bucareste[vizinho]
        filhos.append((novo_f, novo_g, vizinho, caminho + [vizinho]))
    return filhos


if __name__ == '__main__':
    # As três rodadas ilustram a busca manual antes de automatizar a repetição
    # com while na Fase 5.
    inicio = 'Arad'
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    for rodada in [1, 2, 3]:
        # O menor f sai primeiro. Marcamos a cidade como explorada antes de
        # adicionar os filhos para que eles não retornem ao pai.
        fronteira.sort(key=lambda no: no[0])
        no = fronteira.pop(0)
        cidade = no[2]
        explorados.add(cidade)
        print(f'Rodada {rodada}: expandindo {cidade} (f={no[0]}, g={no[1]})')
        fronteira = fronteira + expandir(no, explorados)
        mostrar_fronteira(fronteira)
        print('   explorados:', sorted(explorados))
        print()
