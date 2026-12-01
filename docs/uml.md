# Documentação UML — Busca A*

Os diagramas abaixo documentam a estrutura real do repositório e o comportamento implementado em `a_estrela.py`. Eles seguem os tipos indicados no roteiro: pacotes, classes, objetos, atividade, sequência e estados.

## 1. Pacotes e dependências

O módulo `mapa.py` fornece os mesmos dados às fases didáticas. `a_estrela.py` reúne o algoritmo final; os documentos explicam como acompanhar o código.

```mermaid
flowchart LR
  subgraph dados["Dados"]
    mapa["mapa.py\nmapa_romenia\nheuristica_bucareste"]
  end
  subgraph fases["Fases didáticas"]
    f1["fase1_explorar.py"]
    f2["fase2_caminhos.py"]
    f3["fase3_fronteira.py"]
    f4["fase4_expandir.py"]
    f5["fase5_busca.py"]
  end
  final["a_estrela.py\nprograma final"]
  guia["docs/guia_comentado.md"]
  uml["docs/uml.md"]
  mapa --> f1
  mapa --> f2
  mapa --> f3
  mapa --> f4
  mapa --> f5
  mapa --> final
  guia -. explica .-> fases
  uml -. documenta .-> final
```

## 2. Classes e formas dos dados

O roteiro implementa os dados com `dict`, `list` e `tuple`, não com classes Python próprias. O diagrama mostra esses papéis como tipos UML conceituais.

```mermaid
classDiagram
  class MapaRomenia {
    <<dict>>
    cidade: str
    estradas: list
  }
  class Estrada {
    <<tuple>>
    vizinho: str
    custo_km: int
  }
  class HeuristicaBucharest {
    <<dict>>
    cidade: str
    distancia_estimada_km: int
  }
  class NoBusca {
    <<tuple>>
    f: int
    g: int
    cidade: str
    caminho: list
  }
  MapaRomenia "1" *-- "1..*" Estrada : lista por cidade
  HeuristicaBucharest ..> MapaRomenia : mesmas cidades
  NoBusca --> Estrada : expansão consulta
```

## 3. Objetos em um instante da execução

Esta visão mostra valores concretos: as três estradas que saem de Arad e o nó inicial da busca.

```mermaid
flowchart LR
  arad["mapa_romenia['Arad']"] --> z["('Zerind', 75)"]
  arad --> s["('Sibiu', 140)"]
  arad --> t["('Timisoara', 118)"]
  no["nó inicial\n(366, 0, 'Arad', ['Arad'])"]
```

## 4. Atividade da busca A*

O objetivo é testado quando o nó de menor `f` sai da fronteira. Nós já explorados são descartados; os vizinhos válidos geram novas alternativas.

```mermaid
flowchart TD
  inicio([Início]) --> preparar["Inicializar fronteira e explorados"]
  preparar --> existe{"Fronteira não vazia?"}
  existe -- "não" --> semRota["Devolver sem caminho"]
  existe -- "sim" --> selecionar["Ordenar por f e retirar menor"]
  selecionar --> objetivo{"É o objetivo?"}
  objetivo -- "sim" --> sucesso["Devolver caminho e custo g"]
  objetivo -- "não" --> repetido{"Já foi explorado?"}
  repetido -- "sim" --> existe
  repetido -- "não" --> expandir["Marcar explorado e visitar vizinhos"]
  expandir --> filho{"Vizinho não explorado?"}
  filho -- "sim" --> calcular["Calcular g, h, f e caminho"]
  calcular --> adicionar["Adicionar nó à fronteira"]
  adicionar --> filho
  filho -- "não / próximos vizinhos" --> existe
```

## 5. Sequência de chamadas

`main()` passa o grafo e a heurística para a busca. A busca consulta as estradas e os valores de `h`, depois devolve a rota ao programa principal para impressão.

```mermaid
sequenceDiagram
  participant Principal as main()
  participant Busca as busca_a_estrela()
  participant Mapa as mapa_romenia
  participant H as heuristica_bucareste
  participant Tela as terminal
  Principal->>Busca: início, objetivo, grafo, heurística
  loop enquanto há candidatos
    Busca->>Busca: ordenar fronteira por f e retirar nó
    Busca->>Mapa: obter estradas da cidade atual
    Mapa-->>Busca: vizinhos e custos
    Busca->>H: consultar h(vizinho)
    H-->>Busca: estimativa em km
    Busca->>Busca: calcular f = g + h e enfileirar filhos
  end
  Busca-->>Principal: caminho e custo
  Principal->>Tela: imprimir resultado e conferência
```

## 6. Estados do nó e do arquivo no Git

### Estado do nó durante a busca

```mermaid
stateDiagram-v2
  [*] --> Fronteira: nó gerado
  Fronteira --> Selecionado: menor f removido
  Selecionado --> Objetivo: cidade é o destino
  Selecionado --> Descartado: cidade já explorada
  Selecionado --> Explorado: cidade nova
  Explorado --> Fronteira: filhos válidos adicionados
  Fronteira --> SemRota: fronteira vazia
  Objetivo --> [*]
  Descartado --> Fronteira: próxima iteração
  SemRota --> [*]
```

### Estado de uma alteração até a publicação

```mermaid
stateDiagram-v2
  [*] --> Modificado: editar arquivo
  Modificado --> Preparado: git add
  Preparado --> Commitado: git commit
  Commitado --> Publicado: git push
  Commitado --> Modificado: editar novamente
  Publicado --> Modificado: nova alteração
```

Essa separação ajuda a localizar falhas: a fronteira controla a busca; `git status` controla em que etapa está cada arquivo do projeto.
