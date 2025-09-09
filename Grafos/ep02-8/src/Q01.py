""""""""""
import networkx as nx

def traffic_jam(g, p_list):
   
    heavy_traffic = []
    upstream = []

    congestionados = set(p_list) 
    nao_congestionados = set(g.nodes()) - congestionados

    for x, y in g.edges():
        if g.has_edge(x,y):
            if (x in congestionados and y in congestionados):
                heavy_traffic.append((x,y))
            if (x in nao_congestionados and y in congestionados):
                upstream.append((x,y))

    return heavy_traffic, upstream

"""""""
