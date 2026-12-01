# Guia comentado do código

Este guia explica o que acontece em cada bloco dos arquivos Python do projeto. Os comentários também foram inseridos junto ao código; aqui o foco é acompanhar o fluxo e conferir exemplos de saída sem repetir os arquivos inteiros.

## Como acompanhar

Execute os comandos a partir da pasta `astar-romenia`. Cada fase é independente e importa os mesmos dados de `mapa.py`.

```bash
python fase1_explorar.py
python fase2_caminhos.py
python fase3_fronteira.py
python fase4_expandir.py
python fase5_busca.py
python a_estrela.py
```

No Windows, use `py` no lugar de `python` se esse for o comando disponível.

## `mapa.py` — dados compartilhados

`mapa_romenia` é um dicionário. A chave é o nome da cidade; o valor é uma lista de tuplas `(vizinho, quilômetros)`. A estrada aparece nos dois sentidos porque o mapa é não dirigido. `heuristica_bucareste` é outro dicionário, com a estimativa em linha reta de cada cidade até Bucharest.

O módulo só guarda dados; não imprime uma busca quando é executado. Para inspecionar uma entrada no console Python:

```python
print(mapa_romenia['Arad'])
```

Saída:

```text
[('Zerind', 75), ('Sibiu', 140), ('Timisoara', 118)]
```

Assim, `mapa_romenia['Arad'][1]` é `('Sibiu', 140)`, e o índice `[1]` dessa tupla é `140` km.

## `fase1_explorar.py` — ler e percorrer os dados

1. **Importação e contagens.** O `from mapa import ...` reutiliza as estruturas compartilhadas. `len()` conta as cidades e as estimativas; ambos devem resultar em 20.

   Exemplo de saída:

   ```text
   Quantidade de cidades no mapa: 20
   Quantidade de valores de h(n): 20
   ```

2. **Acesso a uma cidade.** A chave `'Arad'` retorna uma lista. A variável `primeira` recebe o elemento de índice zero; em seguida o código mostra a cidade vizinha e o custo dentro da tupla.

   ```text
   Primeira estrada que sai de Arad: ('Zerind', 75)
    posição [0] -> cidade vizinha: Zerind
    posição [1] -> custo em km    : 75
   ```

3. **Laços `for`.** O primeiro laço desempacota cada par de Arad e imprime uma estrada. O segundo percorre todas as chaves do mapa e conta quantas estradas saem de cada cidade.

   ```text
   Estradas que saem de Arad:
    Arad -> Zerind = 75 km
    Arad -> Sibiu = 140 km
    Arad -> Timisoara = 118 km
   ```

4. **Consulta da heurística.** Para cada vizinho, o código procura `h(vizinho)` no segundo dicionário. Isso antecipa os valores usados no cálculo de `f` na Fase 2.

   ```text
   h(Arad) = 366 km em linha reta até Bucareste
   Zerind     estrada =  75 km    h = 374 km
   Sibiu      estrada = 140 km    h = 253 km
   Timisoara  estrada = 118 km    h = 329 km
   ```

## `fase2_caminhos.py` — calcular `g`, `h` e `f`

1. **`custo_da_estrada(origem, destino)`.** Procura o destino na lista de adjacência da origem. Devolve o custo quando encontra a estrada; devolve `None` quando não há ligação direta.

2. **`custo_do_caminho(caminho)`.** Percorre os pares de cidades consecutivas. O acumulador `total` soma as estradas; uma lista de cidades sem ligação válida gera `ValueError`, em vez de somar um valor inexistente.

3. **`mostrar_g_h_f(caminho)`.** Para cada prefixo do percurso calcula `g`, lê `h` e imprime `f = g + h`. O custo de Fagaras até Bucharest é maior, apesar de usar uma estrada a menos.

   Exemplos de chamadas e saídas:

   ```text
   Arad -> Sibiu custa 140 km
   Arad -> Bucharest custa None (não existe estrada direta)
   Caminho por Fagaras: Arad -> Sibiu -> Fagaras -> Bucharest
      custo = 450 km
   Caminho por Pitesti: Arad -> Sibiu -> Rimnicu Vilcea -> Pitesti -> Bucharest
      custo = 418 km
   ```

   Trecho da tabela de `f`:

   ```text
   cidade           g(n)  h(n)  f(n)
   Arad                0   366   366
   Sibiu             140   253   393
   Rimnicu Vilcea    220   193   413
   Pitesti           317   100   417
   Bucharest         418     0   418
   ```

## `fase3_fronteira.py` — representar e ordenar os nós

Um nó tem a forma `(f, g, cidade, caminho)`. A fronteira é a lista de nós que já foram gerados, mas ainda não expandidos. O código retira Arad, cria um filho por estrada e ordena os filhos pela posição zero da tupla (`f`).

Exemplo após a primeira expansão:

```text
Fronteira ordenada pelo f (posição 0 da tupla):
  (393, 140, 'Sibiu', ['Arad', 'Sibiu'])
  (447, 118, 'Timisoara', ['Arad', 'Timisoara'])
  (449, 75, 'Zerind', ['Arad', 'Zerind'])
Próximo nó a expandir: Sibiu com f = 393
```

`caminho + [vizinho]` faz uma lista nova para cada filho; por isso um irmão não altera o percurso do outro.

## `fase4_expandir.py` — evitar voltar a cidades expandidas

`expandir(no, explorados)` produz os filhos da cidade do nó. O conjunto `explorados` permite testar rapidamente se a cidade já foi expandida; `continue` pula esse vizinho. `mostrar_fronteira` só formata a lista para leitura.

O script faz três rodadas manuais para tornar visível a evolução antes do `while` da Fase 5:

```text
Rodada 1: expandindo Arad (f=366, g=0)
   explorados: ['Arad']
Rodada 2: expandindo Sibiu (f=393, g=140)
   explorados: ['Arad', 'Sibiu']
Rodada 3: expandindo Rimnicu Vilcea (f=413, g=220)
   explorados: ['Arad', 'Rimnicu Vilcea', 'Sibiu']
```

## `fase5_busca.py` — repetir a expansão até o destino

`busca_a_estrela` combina as ideias anteriores. Enquanto houver nós na fronteira, ordena por `f`, retira o menor, verifica o objetivo e, se ainda não chegou, registra a cidade e gera filhos. O teste do objetivo acontece ao retirar o nó: Bucharest pode entrar na fronteira por rotas diferentes e a busca só termina quando a alternativa de menor `f` é escolhida.

Saída resumida:

```text
Caminho: Arad -> Sibiu -> Rimnicu Vilcea -> Pitesti -> Bucharest
Custo : 418 km
Passos : 4 estradas
```

Se a fronteira acabar antes de chegar, a função devolve `(None, infinito)`.

## `a_estrela.py` — programa final e reutilizável

1. **`resumo_fronteira`.** Transforma cada tupla em `Cidade(f)` para que o rastro seja curto.
2. **`busca_a_estrela`.** Recebe grafo e heurística como parâmetros, imprime as iterações quando `mostrar=True` e devolve caminho e custo. Com `mostrar=False`, a mesma função busca sem imprimir o rastro.
3. **`main`.** Executa Arad–Bucharest, exibe o percurso e compara o resultado com o valor esperado do livro. Depois reutiliza a busca a partir de outras quatro cidades.
4. **`if __name__ == '__main__'`.** Garante que `main()` só rode quando o arquivo é iniciado diretamente.

Exemplo do resultado final:

```text
--- Resultado ---
Caminho encontrado: Arad -> Sibiu -> Rimnicu Vilcea -> Pitesti -> Bucharest
Custo real total: 418 km em 4 passos
Conferido: igual ao livro (418 km, 4 passos).

--- Outras origens (sem rastro) ---
Timisoara   536 km  Timisoara -> Arad -> Sibiu -> Rimnicu Vilcea -> Pitesti -> Bucharest
Oradea      429 km  Oradea -> Sibiu -> Rimnicu Vilcea -> Pitesti -> Bucharest
Craiova     239 km  Craiova -> Pitesti -> Bucharest
Iasi        319 km  Iasi -> Vaslui -> Urziceni -> Bucharest
```
