import networkx as nx
from gtufcg.util.import_util import read_multiple_CSV
from gtufcg.util.draw_util import draw_graph,drawgv_graph
from src.Q03 import find_warning_cycles

# Construindo o grafo
NTG01 = nx.DiGraph()
read_multiple_CSV(NTG01,vfilename="data/ntg01_nodes.csv",vid="Node",
                  efilename="data/ntg01_edges.csv",esourceid="Source",etargetid="Target",
                  toInt=['Distance','Speed_Limit','Travel_Time','Traffic_Level'])
# Teste Manual
print(find_warning_cycles(NTG01,'F'))
print(find_warning_cycles(NTG01,'A'))