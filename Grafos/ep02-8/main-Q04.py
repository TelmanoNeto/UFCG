import networkx as nx
from gtufcg.util.import_util import read_multiple_CSV
from gtufcg.util.draw_util import draw_graph,drawgv_graph_vs
from src.Q04 import capacity


# Construindo o grafo
NTG = nx.DiGraph()
name = "ntg01"
read_multiple_CSV(NTG,vfilename="data/"+name+"_nodes.csv",vid="Node",
                  efilename="data/"+name+"_edges.csv",esourceid="Source",etargetid="Target",
                  toInt=['Distance','Speed_Limit','Travel_Time','Traffic_Level'])
# Teste Manual
arcs = NTG.edges
cap = capacity(NTG,arcs)
print(cap)
for u,v in NTG.edges:
    NTG[u][v]['label'] = str(cap[(u,v)])
drawgv_graph_vs(NTG,name='NTG',layoutid="dot",
                width=20, height=25, with_edge_labels=True) #para rodar no colab, use drawgv_graph