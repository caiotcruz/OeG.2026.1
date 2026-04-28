from collections import defaultdict, deque
from typing import List, Tuple, Dict, Set, Optional

def verificaConexo(grafo: Dict[int, List[int]], vInicial: int) -> bool:
    visitados: Set[int] = set()
    fila: deque = deque([vInicial])

    while fila:
        v = fila.popleft()
        if v not in visitados:
            visitados.add(v)
            for vizinho in grafo[v]:
                fila.append(vizinho)

    verticesComArestas = [v for v in grafo if len(grafo[v]) > 0]
    return all(v in visitados for v in verticesComArestas)

def verificaEuleriano(grafo: Dict[int, List[int]]) -> bool:
    return all(len(grafo[v]) % 2 == 0 for v in grafo)

def cicloEuleriano(arestas: List[Tuple[int, int]], vInicial: int) -> Optional[List[int]]:
    grafo: Dict[int, List[int]] = defaultdict(list)
    
    for u, v in arestas:
        grafo[u].append(v)
        grafo[v].append(u)

    if not verificaConexo(grafo, vInicial) or not verificaEuleriano(grafo):
        print("O grafo NÃO é euleriano (não possui ciclo euleriano).")
        return None

    grafoTemp = {v: grafo[v][:] for v in grafo}
    caminho = [vInicial]
    ciclo: List[int] = []

    while caminho:
        v = caminho[-1]
        if grafoTemp[v]:
            w = grafoTemp[v].pop()
            grafoTemp[w].remove(v)
            caminho.append(w)
        else:
            ciclo.append(caminho.pop())

    ciclo.reverse()
    return ciclo

def componentesUniaoBusca(arestas: List[Tuple[int, int]]) -> List[List[int]]:
    parent: Dict[int, int] = {}
    rank: Dict[int, int] = {}

    def makeSet(v: int) -> None:
        parent[v] = v
        rank[v] = 0

    def find(v: int) -> int:
        if parent[v] != v:
            parent[v] = find(parent[v])
        return parent[v]

    def union(u: int, v: int) -> None:
        raizU = find(u)
        raizV = find(v)

        if raizU != raizV:
            if rank[raizU] < rank[raizV]:
                parent[raizU] = raizV
            elif rank[raizU] > rank[raizV]:
                parent[raizV] = raizU
            else:
                parent[raizV] = raizU
                rank[raizU] += 1

    vertices: Set[int] = set()
    for u, v in arestas:
        vertices.add(u)
        vertices.add(v)

    for v in vertices:
        makeSet(v)

    for u, v in arestas:
        union(u, v)

    componentes: Dict[int, List[int]] = {}
    for v in vertices:
        raiz = find(v)
        if raiz not in componentes:
            componentes[raiz] = []
        componentes[raiz].append(v)

    return list(componentes.values())

if __name__ == "__main__":
    arestasUniaoBusca: List[Tuple[int, int]] = [
        (1, 2), (2, 3),     
        (4, 5),             
        (6, 7), (7, 8), (8, 6)  
    ]

    arestasEuleriano: List[Tuple[int, int]] = [
        (1, 2), (2, 3), (3, 1)
    ]

    resultadoCiclo = cicloEuleriano(arestasEuleriano, 1)
    resultadoComponentes = componentesUniaoBusca(arestasUniaoBusca)

    print("Determinação de ciclo euleriano em um grafo euleriano:\n")
    if resultadoCiclo:
        print("Ciclo Euleriano:", resultadoCiclo)
        print("\n\n")

    print("Determinação de componentes usando união-busca:\n")
    print("Componentes conexas:")
    for comp in resultadoComponentes:
        print(comp)