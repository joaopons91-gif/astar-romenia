# -*- coding: utf-8 -*-
# fase3_fronteira.py — Fase 3: nó de busca e fronteira, à mão.
from mapa import mapa_romenia, heuristica_bucareste

# Um nó é uma tupla (f, g, cidade, caminho). f fica na posição 0 para que a
# lista da fronteira possa ser ordenada diretamente pelo custo estimado.
inicio = 'Arad'
g = 0
h = heuristica_bucareste[inicio]
no_inicial = (g + h, g, inicio, [inicio])

# A fronteira guarda nós gerados que ainda aguardam expansão. No começo só
# existe o nó de Arad.
fronteira = [no_inicial]
print('Fronteira no começo:', fronteira)

# pop(0) remove o primeiro nó. Neste primeiro exemplo há apenas Arad; depois,
# os nós serão ordenados antes da remoção para escolher o menor f.
no = fronteira.pop(0)
f_atual, g_atual, cidade_atual, caminho = no
print()
print('Nó retirado:', no)
print(' f =', f_atual, '| g =', g_atual, '| cidade =', cidade_atual,
      '| caminho =', caminho)
print('Fronteira agora:', fronteira)

# Expandir Arad significa criar um nó filho para cada estrada que sai dela.
# caminho + [vizinho] cria uma lista nova e preserva o caminho do pai.
for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
    novo_g = g_atual + custo_estrada
    novo_h = heuristica_bucareste[vizinho]
    novo_f = novo_g + novo_h
    novo_caminho = caminho + [vizinho]
    fronteira.append((novo_f, novo_g, vizinho, novo_caminho))

print()
print('Fronteira depois de expandir Arad (ordem de inserção):')
for item in fronteira:
    print(' ', item)

# A fronteira foi preenchida na ordem do mapa. sort com lambda a reordena por
# no[0], isto é, pelo f, e o primeiro passa a ser o próximo candidato.
fronteira.sort(key=lambda no: no[0])
print()
print('Fronteira ordenada pelo f (posição 0 da tupla):')
for item in fronteira:
    print(' ', item)

proximo = fronteira.pop(0)
print()
print('Próximo nó a expandir:', proximo[2], 'com f =', proximo[0])
