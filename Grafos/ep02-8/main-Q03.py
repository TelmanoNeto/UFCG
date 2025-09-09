import networkx as nx
from gtufcg.util.import_util import read_multiple_CSV
from gtufcg.util.draw_util import draw_graph,drawgv_graph
from src.Q03 import underground_estimate

# Construindo o grafo
NTG = nx.DiGraph()
name = "ntg01"
read_multiple_CSV(NTG,vfilename="data/"+name+"_nodes.csv",vid="Node",
                  efilename="data/"+name+"_edges.csv",esourceid="Source",etargetid="Target",
                  toInt=['Distance','Speed_Limit','Travel_Time','Traffic_Level'])
# Teste Manual
p_list = ['B', 'E', 'G', 'H', 'A']
print(underground_estimate(NTG, p_list))
cost, tree = underground_estimate(NTG, p_list)

print(tree.nodes)
print(tree.edges(data=True))
print(f'Estimativa da extensão total: {cost}')

draw_graph(tree,layoutid="kamada_kawai_layout", 
           edge_labels = nx.get_edge_attributes(tree, 'Distance'))