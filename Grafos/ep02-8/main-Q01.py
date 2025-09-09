import networkx as nx
from gtufcg.util.import_util import read_multiple_CSV
from gtufcg.util.draw_util import draw_graph
from src.Q01 import traffic_jam

# Construindo o grafo
NTG = nx.DiGraph()
name = 'ntg01'
read_multiple_CSV(NTG,vfilename="data/"+name+"_nodes.csv",vid="Node",
                  efilename="data/"+name+"_edges.csv",esourceid="Source",etargetid="Target",
                  toInt=['Distance','Speed_Limit','Travel_Time','Traffic_Level'])

# Teste Manual
jam_nodes = ['D', 'F', 'H']
heavy_traffic, upstream = traffic_jam(NTG,jam_nodes)
others = [(u,v) for u,v in NTG.edges if not (u,v) in heavy_traffic+upstream]
print(heavy_traffic)
print(upstream)

draw_graph(NTG, layoutid="kamada_kawai_layout", 
           eset=[heavy_traffic,upstream], esetcolor=['red','orange','lightgray'],
           esetlabel=['heavy_traffic','upstream','free'],
           nset=[jam_nodes], nsetcolor=['pink','lightgray'])