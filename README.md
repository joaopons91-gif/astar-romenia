# astar-romenia

Busca A* de Arad a Bucareste (Russell & Norvig, cap. 3), feita em seis fases na disciplina IIA-008 Inteligência Artificial I.

Aluno(a): João Henrique Pons de Oliveira

## Como rodar

Requer Python 3. Execute a partir desta pasta:

```bash
python a_estrela.py
```

Para Windows, `py a_estrela.py` também pode ser usado se o comando `python` não estiver disponível.

## Resultado

```text
Caminho encontrado: Arad -> Sibiu -> Rimnicu Vilcea -> Pitesti -> Bucharest
Custo real total: 418 km em 4 passos
Conferido: igual ao livro (418 km, 4 passos).
```

## Fases

| Arquivo | Conteúdo |
|---|---|
| `mapa.py` | Mapa rodoviário e heurística até Bucareste |
| `fase1_explorar.py` | Navegação e exploração dos dados |
| `fase2_caminhos.py` | Custo do caminho e valores g, h e f |
| `fase3_fronteira.py` | Nó de busca e fronteira, passo a passo |
| `fase4_expandir.py` | Expansão de nós e conjunto de explorados |
| `fase5_busca.py` | Busca A* com laço `while` |
| `a_estrela.py` | Programa completo da busca A* |

## Documentação do projeto

- [Guia comentado do código, com exemplos de saída](docs/guia_comentado.md)
- [Diagramas UML revisados](docs/uml.md)

## Licença e referência

Exercício acadêmico baseado em Russell e Norvig, *Inteligência Artificial*, 3ª edição, capítulo 3.
