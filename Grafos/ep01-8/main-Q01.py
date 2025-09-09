import networkx as nx
from gtufcg.util.import_util import read_multiple_CSV
from gtufcg.util.draw_util import draw_graph,drawgv_graph
from src.Q01 import best_path

# Construindo o grafo

NTG01 = nx.DiGraph()
read_multiple_CSV(NTG01,vfilename="data/ntg01_nodes.csv",vid="Node",
                  efilename="data/ntg01_edges.csv",esourceid="Source",etargetid="Target",
                  toInt=['Distance','Speed_Limit','Travel_Time','Traffic_Level'])

# Teste Manual
print(best_path(NTG01,'A','H','Distance'))
print(best_path(NTG01,'A','H','Travel_Time'))
print(best_path(NTG01,'A','H','Speed_Limit'))
print(best_path(NTG01,'A','H','Traffic_Level'))
