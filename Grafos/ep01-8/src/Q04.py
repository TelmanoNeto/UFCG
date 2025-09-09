import networkx as nx
import heapq

def neighborhood(g,s,threshold):
    if any([
        g is None or not g.has_node(s),
        s is None,
        threshold is None or threshold < 0,
    ]): return None

    nodes = set()
    q = []
    heapq.heappush(q, (0, s))

    while len(q):
        dist, node = heapq.heappop(q)
        if node in nodes: continue

        nodes.add(node)
        for out_node in g.successors(node):
            edge = g[node][out_node]
            d = dist + edge['Distance']
            if d > threshold: continue
            heapq.heappush(q, (d, out_node))

    return nx.subgraph(g, nodes)