# -*- coding: utf-8 -*-
# fase1_explorar.py — Fase 1: navegar nos dados, sem busca.
# Os comentários dividem a exploração em perguntas simples: quantas cidades
# existem, como consultar uma chave e como percorrer estradas e heurísticas.

# Os dados ficam em mapa.py para que todas as fases usem o mesmo mapa.
from mapa import mapa_romenia, heuristica_bucareste

# len() conta as chaves de cada dicionário. Os dois números devem ser 20;
# isso também ajuda a perceber se o mapa ou a heurística ficou incompleto.
print('Quantidade de cidades no mapa:', len(mapa_romenia))
print('Quantidade de valores de h(n):', len(heuristica_bucareste))

# A chave 'Arad' devolve sua lista de estradas. type() mostra que o valor é
# uma lista, e cada item dessa lista é uma tupla (vizinho, custo).
vizinhos_arad = mapa_romenia['Arad']
print()
print('Vizinhos de Arad:', vizinhos_arad)
print('Tipo do valor:', type(vizinhos_arad))

# Índices começam em zero: o item 0 é a primeira estrada; nela, [0] é a cidade
# vizinha e [1] é o custo em quilômetros.
primeira = vizinhos_arad[0]
print()
print('Primeira estrada que sai de Arad:', primeira)
print(' posição [0] -> cidade vizinha:', primeira[0])
print(' posição [1] -> custo em km    :', primeira[1])

print()
# O for desempacota cada tupla em duas variáveis para imprimir uma estrada por
# linha, sem precisar acessar os índices manualmente.
print('Estradas que saem de Arad:')
for vizinho, custo in mapa_romenia['Arad']:
    print(' Arad ->', vizinho, '=', custo, 'km')

print()
# Percorrer o dicionário percorre suas chaves (cidades). len() conta quantas
# estradas saem de cada uma; a f-string alinha os nomes em coluna.
print('Número de estradas de cada cidade:')
for cidade in mapa_romenia:
    quantidade = len(mapa_romenia[cidade])
    print(f' {cidade:<15} {quantidade} estrada(s)')

print()
# Aqui juntamos informações dos dois dicionários: para cada estrada de Arad,
# mostramos o custo real da estrada e a estimativa h do vizinho.
print('h(Arad) =', heuristica_bucareste['Arad'], 'km em linha reta até Bucareste')
print('Para cada vizinho de Arad: custo da estrada e h(vizinho)')
for vizinho, custo in mapa_romenia['Arad']:
    h = heuristica_bucareste[vizinho]
    print(f' {vizinho:<10} estrada = {custo:>3} km    h = {h:>3} km')
