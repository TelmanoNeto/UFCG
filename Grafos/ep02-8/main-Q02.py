import networkx as nx
from gtufcg.util.import_util import read_multiple_CSV
from gtufcg.util.draw_util import draw_graph,drawgv_graph
from src.Q02 import articulation_points

# Construindo o grafo
NTG = nx.DiGraph()
name = "ntg01"
read_multiple_CSV(NTG,vfilename="data/"+name+"_nodes.csv",vid="Node",
                  efilename="data/"+name+"_edges.csv",esourceid="Source",etargetid="Target",
                  toInt=['Distance','Speed_Limit','Travel_Time','Traffic_Level'])

# Teste Manual
p_type = "intersection"
a_points = articulation_points(NTG,p_type)


# labels no desenho apresentam a primeira letra do tipo de ponto
node_labels = {n:f"{n}: {NTG.nodes[n]['Type'][0]}" for n in NTG.nodes}
draw_graph(NTG,layoutid="kamada_kawai_layout", 
           node_labels = node_labels, font_size=10,
           nset=[a_points],nsetcolor=['pink','lightgray'])



