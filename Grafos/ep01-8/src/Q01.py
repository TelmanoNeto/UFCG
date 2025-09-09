import networkx as nx

def findSpeedLimitMax(g):
    max = 0
    for u, v, data in g.edges(data=True):
        if data['Speed_Limit'] > max:
            max = data['Speed_Limit']
    return max

def addSpeedLimitComplementaryValue(g, maxValue):
    for u, v, data in g.edges(data=True):
            data['Speed_Limit_Complementary'] = maxValue - data['Speed_Limit']
# g - grafo
# s - source
# t - target
# attr - atributo que será utilizado para calcular o melhor caminho

def best_path(g,s,t,attr):
    if attr not in ["Distance", "Travel_Time", "Speed_Limit", "Traffic_Level"]:
        return None
    
    if g is None or s is None or t is None or attr is None:
        return None
    
    if s not in g.nodes or t not in g.nodes:
        return None

    if attr == "Speed_Limit":  
        addSpeedLimitComplementaryValue(g, findSpeedLimitMax(g))
        attr = "Speed_Limit_Complementary"


    allShortestPaths =  list(nx.all_shortest_paths(g, source=s, target=t, weight=attr))
    if len(allShortestPaths) == 0:
        return None
    return allShortestPaths