import networkx as nx
from gtufcg.util.import_util import read_multiple_CSV
from gtufcg.util.draw_util import draw_graph,drawgv_graph
from src.Q02 import best_composite_path

# Construindo o grafo
NTG01 = nx.DiGraph()
read_multiple_CSV(NTG01,vfilename="data/ntg01_nodes.csv",vid="Node",
                  efilename="data/ntg01_edges.csv",esourceid="Source",etargetid="Target",
                  toInt=['Distance','Speed_Limit','Travel_Time','Traffic_Level'])
# Teste Manual
print(best_composite_path(NTG01,'A','H',{'Distance': 0.3,'Travel_Time': 0.4,'Speed_Limit': 0.2,'Traffic_Level': 0.1}))
print(best_composite_path(NTG01,'A','H',{'Distance': 0.1,'Travel_Time': 0.1,'Speed_Limit': 0.1,'Traffic_Level': 0.7}))
print(best_composite_path(NTG01,'A','H',{'Distance': 0.8,'Travel_Time': 0.1,'Speed_Limit': 0.1,'Traffic_Level': 0.0}))
