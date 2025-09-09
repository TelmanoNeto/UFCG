import networkx as nx

def rotateCycle(cycle, s):
    index = cycle.index(s)
    aux = []
    for i in range(index, len(cycle)):
        aux.append(cycle[i])
    for i in range(index):
        aux.append(cycle[i])
    return aux

def find_warning_cycles(g,s):
    # Escreva seu código aqui
    if g is None or s is None: return None
    if s not in g.nodes: return None

    cycles = list(nx.simple_cycles(g))
    ans = []

    for i in range(len(cycles)):
        if s not in cycles[i]: continue
        if len(cycles[i]) > 4 or len(cycles) < 2: continue

        traffic_invalid = False

        for j in range(len(cycles[i])):
            k = (j + 1) % len(cycles[i])

            cycleEdge = g.edges[(cycles[i][j], cycles[i][k])]
            if cycleEdge["Traffic_Level"] > 5:
                traffic_invalid = True
                break
            
            if not traffic_invalid: continue
            cycles[i] = rotateCycle(cycles[i], s)
            ans.append(cycles[i])
    return ans