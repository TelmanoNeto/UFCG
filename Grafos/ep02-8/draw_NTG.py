import networkx as nx
from gtufcg.util.import_util import read_multiple_CSV
from gtufcg.util.draw_util import drawgv_graph_vs


# Construindo o grafo
name = 'ntg04'
NTG = nx.DiGraph()
read_multiple_CSV(NTG,vfilename="data/"+name+"_nodes.csv",vid="Node",
                  efilename="data/"+name+"_edges.csv",esourceid="Source",etargetid="Target",
                  toInt=['Distance','Speed_Limit','Travel_Time','Traffic_Level'])

edge_labels = {(u,v):f"D{NTG[u][v]["Distance"]}|T{NTG[u][v]["Travel_Time"]}|S{NTG[u][v]["Speed_Limit"]}|L{NTG[u][v]["Traffic_Level"]}" for u,v in NTG.edges}
for u,v in NTG.edges:
    NTG[u][v]['label'] = edge_labels[(u,v)]

print(NTG.edges)

drawgv_graph_vs(NTG,name=name.upper(),layoutid='dot',
                with_edge_labels=True,width=25,height=20) # In google colab, use drawgv_graph
