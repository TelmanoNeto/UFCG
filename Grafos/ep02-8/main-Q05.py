import networkx as nx
from gtufcg.util.import_util import read_multiple_CSV
from gtufcg.util.draw_util import draw_graph,drawgv_graph_vs
from src.Q05 import flow_analysis

# Construindo o grafo
NTG01 = nx.DiGraph()
read_multiple_CSV(NTG01,vfilename="data/ntg01_nodes.csv",vid="Node",
                  efilename="data/ntg01_edges.csv",esourceid="Source",etargetid="Target",
                  toInt=['Distance','Speed_Limit','Travel_Time','Traffic_Level'])

s = 'A'
t = 'H'
flow_net, val_f, f, X, min_cut_arcs = flow_analysis(NTG01,s,t)
print(f"Valor do fluxo máximo/capacidade do corte mínimo: {val_f}")
print(f"Fluxo máximo: {f}")
print(f"Partição X para cálculo do corte mínimo: {X}")
print(f"Corte mínimo: {min_cut_arcs}")

# Calculando o label dos arcos para o desenho     
for u,v in flow_net.edges:
  flow_net[u][v]['label'] = f"{f[u][v]}/{flow_net[u][v]['capacity']}"
draw_graph(flow_net, pos=nx.bfs_layout(NTG01,s), #layoutid="kamada_kawai_layout",
           edge_labels=nx.get_edge_attributes(flow_net,'label'),
           eset = [min_cut_arcs], esetcolor = ["red","gray"], 
           nset=[[s,t]],nsetcolor=['orange','white'])
           

