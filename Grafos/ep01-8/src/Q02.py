import networkx as nx

ranges = {
    'Distance': (2, 15),        # (min, max)
    'Travel_Time': (1, 25),
    'Speed_Limit': (25, 100),
    'Traffic_Level': (1, 10),
}

def computeNormalizedValue(g, attr_w):
    for u, v, data in g.edges(data=True):
        compound_value = 0
        
        for key, value in data.items():
            if key in ranges:
                min, max = ranges[key]
                if key == 'Speed_Limit':
                    value = max - (value - min) # Calcula Speed_Limit_Complementary

                normalized_value = (value - min) / (max - min)
                compound_value += normalized_value * attr_w[key]

        data['Compound_value'] = compound_value

def best_composite_path(g,s,t,attr_w):
    if g is None or s is None or t is None or attr_w is None:
        return None
    
    if "Distance" not in attr_w or "Travel_Time" not in attr_w or "Speed_Limit" not in attr_w or "Traffic_Level" not in attr_w:
        return None

    if s not in g.nodes or t not in g.nodes:
        return None
    
    computeNormalizedValue(g, attr_w)

    allShortestPaths =  list(nx.all_shortest_paths(g, source=s, target=t, weight='Compound_value'))

    if len(allShortestPaths) == 0:
        return None
    return allShortestPaths