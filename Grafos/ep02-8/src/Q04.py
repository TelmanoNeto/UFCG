import networkx as nx

def capacity(g, a_list):
    # Escreva aqui seu código

    if g is None or len(list(g.nodes)) == 0 or a_list is None: return None

    def calcula_carros (velocidade, dist):
        if velocidade is None or dist is None: return
        distancia_segura = round(round(velocidade / 3.6) / 2)
        return round (dist / distancia_segura)

    res = {}

    for u,v in a_list:
        if g.has_edge(u, v):
            data = g[u][v]
            distance = data.get('Distance')
            speed_limit = data.get('Speed_Limit')

        else: return None
        res[(u, v)] = calcula_carros(speed_limit, distance)

    return res