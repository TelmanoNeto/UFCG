import networkx as nx

def bottlenecks(g,threshold):
    if not g: return None
    if threshold is None or threshold < 0: return None

    nodes = []
    for node in g.nodes:
        s_in = sum([edge[2]['Traffic_Level'] for edge in g.in_edges(node, data=True)])
        s_out = sum([edge[2]['Traffic_Level'] for edge in g.out_edges(node, data=True)])
        s = s_in + s_out
        if s >= threshold and g.nodes[node]['Type'] == 'intersection':
            nodes.append(node)

    return nodes