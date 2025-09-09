############################
# Execute no terminal: python -m unittest test/test_Q05.py

import unittest
import networkx as nx
from parameterized import parameterized
from src.Q05 import flow_analysis
from test.import_util import read_multiple_CSV

# Test Data
NTG01 = nx.DiGraph()
read_multiple_CSV(NTG01,vfilename="data/ntg01_nodes.csv",vid="Node",
                  efilename="data/ntg01_edges.csv",esourceid="Source",etargetid="Target",
                  toInt=['Distance','Speed_Limit','Travel_Time','Traffic_Level'])
NTG02 = nx.DiGraph()
read_multiple_CSV(NTG02,vfilename="data/ntg02_nodes.csv",vid="Node",
                  efilename="data/ntg02_edges.csv",esourceid="Source",etargetid="Target",
                  toInt=['Distance','Speed_Limit','Travel_Time','Traffic_Level'])
NTG03 = nx.DiGraph()
read_multiple_CSV(NTG03,vfilename="data/ntg03_nodes.csv",vid="Node",
                  efilename="data/ntg03_edges.csv",esourceid="Source",etargetid="Target",
                  toInt=['Distance','Speed_Limit','Travel_Time','Traffic_Level'])
NTG04 = nx.DiGraph()
read_multiple_CSV(NTG04,vfilename="data/ntg04_nodes.csv",vid="Node",
                  efilename="data/ntg04_edges.csv",esourceid="Source",etargetid="Target",
                  toInt=['Distance','Speed_Limit','Travel_Time','Traffic_Level'])
NTG05 = nx.DiGraph()
read_multiple_CSV(NTG05,vfilename="data/ntg05_nodes.csv",vid="Node",
                  efilename="data/ntg05_edges.csv",esourceid="Source",etargetid="Target",
                  toInt=['Distance','Speed_Limit','Travel_Time','Traffic_Level'])
NTG06 = nx.DiGraph()
read_multiple_CSV(NTG06,vfilename="data/ntg06_nodes.csv",vid="Node",
                  efilename="data/ntg06_edges.csv",esourceid="Source",etargetid="Target",
                  toInt=['Distance','Speed_Limit','Travel_Time','Traffic_Level'])
NTG07 = nx.DiGraph()
read_multiple_CSV(NTG07,vfilename="data/ntg07_nodes.csv",vid="Node",
                  efilename="data/ntg07_edges.csv",esourceid="Source",etargetid="Target",
                  toInt=['Distance','Speed_Limit','Travel_Time','Traffic_Level'])

# Recupera o nome da variável global para identificar dados do teste que falha
def get_var_name(var):
    for name, value in globals().items():
        if value is var:
            return name
# Determina se um fluxo é válido        
def is_valid_flow (net,f,s,t,val_f):
    list_nodes = list(net.nodes)
    list_nodes.remove(s)
    list_nodes.remove(t)
    sum_flow = lambda a_list: sum([f[u][v] for u,v in a_list])
    for n in list_nodes:
        list_nodes_without_n = filter(lambda x: x != n, list_nodes+[s,t])
        in_arcs = nx.edge_boundary(net,list_nodes_without_n)
        out_arcs = nx.edge_boundary(net,[n])
        if not sum_flow(in_arcs) == sum_flow(out_arcs):
            return False
    if not sum_flow(nx.edge_boundary(net,[s]))==val_f:
        return False
    if not sum_flow(nx.edge_boundary(net,filter(lambda x: x != t, list_nodes+[s])))==val_f:
        return False
    return True

# Determina se um fluxo é viável
def is_feasible_flow (net,f):
    for u,v in net.edges:
        if net[u][v]['capacity'] < f[u][v] and f[u][v]>=0:
            return False
    return True 

class Test_flow_analysis (unittest.TestCase):
    @parameterized.expand([
        [NTG01,"A","H",{'A': {'B': {'capacity': 7}, 'D': {'capacity': 12}, 'G': {'capacity': 12}}, 'B': {'C': {'capacity': 75}}, 'C': {'D': {'capacity': 67}, 'E': {'capacity': 12}}, 'D': {'F': {'capacity': 12}}, 'F': {'H': {'capacity': 10}}, 'H': {}, 'E': {'H': {'capacity': 13}}, 'G': {'C': {'capacity': 50}}},22],
        [NTG01,"B","E",{'B': {'C': {'capacity': 75}, 'A': {'capacity': 7}}, 'C': {'E': {'capacity': 12}}, 'E': {}, 'A': {'G': {'capacity': 12}}, 'G': {'C': {'capacity': 50}}},12],
        [NTG01,"E","H",{'E': {'G': {'capacity': 67}, 'H': {'capacity': 13}}, 'G': {'C': {'capacity': 50}}, 'C': {'D': {'capacity': 67}}, 'D': {'F': {'capacity': 12}}, 'F': {'H': {'capacity': 10}}, 'H': {}},23],
        [NTG01,"A","C",{'A': {'B': {'capacity': 7}, 'G': {'capacity': 12}}, 'B': {'C': {'capacity': 75}}, 'C': {}, 'G': {'C': {'capacity': 50}}},19],
        [NTG01,"F","G",{'F': {'A': {'capacity': 14}}, 'A': {'B': {'capacity': 7}, 'G': {'capacity': 12}}, 'B': {'C': {'capacity': 75}}, 'C': {'E': {'capacity': 12}}, 'E': {'G': {'capacity': 67}}, 'G': {}},14],
        [NTG01,"E","C",{'E': {'G': {'capacity': 67}, 'H': {'capacity': 13}}, 'G': {'C': {'capacity': 50}}, 'C': {}, 'H': {'D': {'capacity': 75}}, 'D': {'F': {'capacity': 12}}, 'F': {'A': {'capacity': 14}}, 'A': {'B': {'capacity': 7}, 'G': {'capacity': 12}}, 'B': {'C': {'capacity': 75}}},57],
        [NTG02,"C3E8","NZCNR",{'C3E8': {'XM': {'capacity': 34}, 'NZCNR': {'capacity': 21}}, 'XM': {'G': {'capacity': 155}, 'OI': {'capacity': 42}}, 'G': {'T': {'capacity': 47}}, 'T': {'PPY1': {'capacity': 17}}, 'PPY1': {'B': {'capacity': 17}}, 'B': {'NZCNR': {'capacity': 8}}, 'NZCNR': {}, 'OI': {'X7YD': {'capacity': 24}}, 'X7YD': {'T': {'capacity': 36}}},29],
        [NTG02,"T","XM",{'T': {'PPY1': {'capacity': 17}}, 'PPY1': {'B': {'capacity': 17}, 'G': {'capacity': 13}}, 'B': {'NZCNR': {'capacity': 8}, 'G': {'capacity': 35}}, 'NZCNR': {'W': {'capacity': 45}, 'G': {'capacity': 31}}, 'W': {'G': {'capacity': 21}}, 'G': {'XM': {'capacity': 20}, 'C3E8': {'capacity': 29}}, 'XM': {}, 'C3E8': {'XM': {'capacity': 34}}},17],
        [NTG02,"PPY1","X7YD",{'PPY1': {'B': {'capacity': 17}, 'G': {'capacity': 13}}, 'B': {'NZCNR': {'capacity': 8}, 'G': {'capacity': 35}}, 'NZCNR': {'W': {'capacity': 45}, 'G': {'capacity': 31}}, 'W': {'G': {'capacity': 21}}, 'G': {'XM': {'capacity': 20}, 'C3E8': {'capacity': 29}}, 'XM': {'OI': {'capacity': 42}}, 'OI': {'X7YD': {'capacity': 24}}, 'X7YD': {}, 'C3E8': {'XM': {'capacity': 34}}},24],
        [NTG02,"XM","OI",{'XM': {'OI': {'capacity': 42}}, 'OI': {}},42],
        [NTG02,"X7YD","XM",{'X7YD': {'T': {'capacity': 36}}, 'T': {'PPY1': {'capacity': 17}}, 'PPY1': {'B': {'capacity': 17}, 'G': {'capacity': 13}}, 'B': {'NZCNR': {'capacity': 8}, 'G': {'capacity': 35}}, 'NZCNR': {'W': {'capacity': 45}, 'G': {'capacity': 31}}, 'W': {'G': {'capacity': 21}}, 'G': {'XM': {'capacity': 20}, 'C3E8': {'capacity': 29}}, 'XM': {}, 'C3E8': {'XM': {'capacity': 34}}},17],
        [NTG02,"C3E8","G",{'C3E8': {'XM': {'capacity': 34}, 'NZCNR': {'capacity': 21}}, 'XM': {'G': {'capacity': 155}, 'OI': {'capacity': 42}}, 'G': {}, 'OI': {'X7YD': {'capacity': 24}}, 'X7YD': {'T': {'capacity': 36}}, 'T': {'PPY1': {'capacity': 17}}, 'PPY1': {'B': {'capacity': 17}, 'G': {'capacity': 13}}, 'B': {'NZCNR': {'capacity': 8}, 'G': {'capacity': 35}}, 'NZCNR': {'W': {'capacity': 45}, 'G': {'capacity': 31}, 'T': {'capacity': 32}}, 'W': {'G': {'capacity': 21}, 'PPY1': {'capacity': 21}, 'B': {'capacity': 12}}},55],
        [NTG02,"B","X7YD",{'B': {'NZCNR': {'capacity': 8}, 'G': {'capacity': 35}}, 'NZCNR': {'T': {'capacity': 32}, 'W': {'capacity': 45}, 'G': {'capacity': 31}}, 'T': {'PPY1': {'capacity': 17}}, 'PPY1': {'G': {'capacity': 13}}, 'G': {'XM': {'capacity': 20}, 'C3E8': {'capacity': 29}}, 'XM': {'OI': {'capacity': 42}}, 'OI': {'X7YD': {'capacity': 24}}, 'X7YD': {}, 'C3E8': {'XM': {'capacity': 34}}, 'W': {'G': {'capacity': 21}, 'PPY1': {'capacity': 21}}},24],
        [NTG02,"T","C3E8",{'T': {'PPY1': {'capacity': 17}}, 'PPY1': {'B': {'capacity': 17}, 'G': {'capacity': 13}}, 'B': {'NZCNR': {'capacity': 8}, 'G': {'capacity': 35}}, 'NZCNR': {'W': {'capacity': 45}, 'G': {'capacity': 31}}, 'W': {'G': {'capacity': 21}}, 'G': {'C3E8': {'capacity': 29}}, 'C3E8': {}},17],
        [NTG03,"YMOOG","RZ",{'YMOOG': {'AH': {'capacity': 16}, 'YZ7': {'capacity': 22}}, 'AH': {'V': {'capacity': 20}}, 'V': {'G': {'capacity': 6}}, 'G': {'YZ7': {'capacity': 60}, 'N4XYA': {'capacity': 6}}, 'YZ7': {'O0Y': {'capacity': 17}, 'V': {'capacity': 34}}, 'O0Y': {'Y': {'capacity': 82}}, 'Y': {'RZ': {'capacity': 59}, 'V': {'capacity': 7}, 'G': {'capacity': 25}, 'AH': {'capacity': 23}}, 'RZ': {}, 'N4XYA': {'RZ': {'capacity': 67}, 'RK': {'capacity': 88}}, 'RK': {'YZ7': {'capacity': 13}}},23],
        [NTG03,"YZ7","G",{'YZ7': {'O0Y': {'capacity': 17}, 'V': {'capacity': 34}}, 'O0Y': {'RK': {'capacity': 15}, 'YMOOG': {'capacity': 24}, 'Y': {'capacity': 82}}, 'RK': {'YMOOG': {'capacity': 8}}, 'YMOOG': {'AH': {'capacity': 16}}, 'AH': {'V': {'capacity': 20}}, 'V': {'G': {'capacity': 6}}, 'G': {}, 'Y': {'V': {'capacity': 7}, 'G': {'capacity': 25}, 'RZ': {'capacity': 59}, 'AH': {'capacity': 23}}, 'RZ': {'N4XYA': {'capacity': 45}, 'AH': {'capacity': 50}}, 'N4XYA': {'V': {'capacity': 8}, 'RK': {'capacity': 88}}},23],
        [NTG03,"G","YZ7",{'G': {'YZ7': {'capacity': 60}, 'V': {'capacity': 24}, 'N4XYA': {'capacity': 6}}, 'YZ7': {}, 'V': {'YMOOG': {'capacity': 46}}, 'YMOOG': {'YZ7': {'capacity': 22}}, 'N4XYA': {'RZ': {'capacity': 67}, 'V': {'capacity': 8}, 'RK': {'capacity': 88}}, 'RZ': {'AH': {'capacity': 50}}, 'AH': {'V': {'capacity': 20}}, 'RK': {'YMOOG': {'capacity': 8}, 'YZ7': {'capacity': 13}}},88],
        [NTG03,"YZ7","RK",{'YZ7': {'O0Y': {'capacity': 17}, 'V': {'capacity': 34}}, 'O0Y': {'RK': {'capacity': 15}, 'YMOOG': {'capacity': 24}, 'Y': {'capacity': 82}}, 'RK': {}, 'YMOOG': {'AH': {'capacity': 16}}, 'AH': {'V': {'capacity': 20}}, 'V': {'G': {'capacity': 6}}, 'G': {'N4XYA': {'capacity': 6}}, 'N4XYA': {'RK': {'capacity': 88}}, 'Y': {'V': {'capacity': 7}, 'G': {'capacity': 25}, 'RZ': {'capacity': 59}, 'AH': {'capacity': 23}}, 'RZ': {'N4XYA': {'capacity': 45}, 'AH': {'capacity': 50}}},23],
        [NTG03,"O0Y","N4XYA",{'O0Y': {'RK': {'capacity': 15}, 'YMOOG': {'capacity': 24}, 'Y': {'capacity': 82}}, 'RK': {'YMOOG': {'capacity': 8}, 'YZ7': {'capacity': 13}}, 'YMOOG': {'AH': {'capacity': 16}, 'YZ7': {'capacity': 22}}, 'AH': {'V': {'capacity': 20}}, 'V': {'G': {'capacity': 6}}, 'G': {'N4XYA': {'capacity': 6}}, 'N4XYA': {}, 'YZ7': {'V': {'capacity': 34}}, 'Y': {'V': {'capacity': 7}, 'G': {'capacity': 25}, 'RZ': {'capacity': 59}, 'AH': {'capacity': 23}}, 'RZ': {'N4XYA': {'capacity': 45}, 'AH': {'capacity': 50}}},51],
        [NTG04,"TY3","EDK",{'TY3': {'K0': {'capacity': 10}}, 'K0': {'V3B': {'capacity': 19}}, 'V3B': {'SL8CK': {'capacity': 18}}, 'SL8CK': {'WS': {'capacity': 7}}, 'WS': {'EDK': {'capacity': 10}}, 'EDK': {}},7],
        [NTG04,"GFV","EDK",{'GFV': {'V3B': {'capacity': 7}, 'VC9': {'capacity': 50}}, 'V3B': {'SL8CK': {'capacity': 18}}, 'SL8CK': {'WS': {'capacity': 7}}, 'WS': {'EDK': {'capacity': 10}}, 'EDK': {}, 'VC9': {'TY3': {'capacity': 22}}, 'TY3': {'K0': {'capacity': 10}}, 'K0': {'V3B': {'capacity': 19}}},7],
        [NTG04,"TY3","WS",{'TY3': {'K0': {'capacity': 10}}, 'K0': {'V3B': {'capacity': 19}}, 'V3B': {'SL8CK': {'capacity': 18}}, 'SL8CK': {'WS': {'capacity': 7}}, 'WS': {}},7],
        [NTG04,"V3B","GFV",{'V3B': {'SL8CK': {'capacity': 18}}, 'SL8CK': {'GFV': {'capacity': 13}, 'WS': {'capacity': 7}}, 'GFV': {}, 'WS': {'GFV': {'capacity': 7}}},18],
        [NTG04,"V3B","TY3",{'V3B': {'SL8CK': {'capacity': 18}, 'VC9': {'capacity': 16}, 'TY3': {'capacity': 9}}, 'SL8CK': {'GFV': {'capacity': 13}, 'WS': {'capacity': 7}, 'VC9': {'capacity': 121}}, 'GFV': {'VC9': {'capacity': 50}}, 'VC9': {'TY3': {'capacity': 22}}, 'TY3': {}, 'WS': {'GFV': {'capacity': 7}}},31],
        [NTG05,"AN","LL1",{'AN': {'Z': {'capacity': 15}, 'B5UJ': {'capacity': 13}}, 'Z': {'XKY4': {'capacity': 5}, 'T': {'capacity': 22}, 'P': {'capacity': 14}, 'LPCC': {'capacity': 18}, 'W1': {'capacity': 14}, 'XPQ': {'capacity': 28}}, 'XKY4': {'P': {'capacity': 12}, 'SYYY': {'capacity': 17}}, 'P': {'HM': {'capacity': 14}, 'BK5G': {'capacity': 32}, 'IPO': {'capacity': 5}, 'Z': {'capacity': 39}}, 'HM': {'Q': {'capacity': 107}, 'SYYY': {'capacity': 44}, 'B5UJ': {'capacity': 55}, 'LPCC': {'capacity': 8}, 'RF': {'capacity': 12}, 'T': {'capacity': 12}, 'P': {'capacity': 5}, 'XKY4': {'capacity': 11}}, 'Q': {'SYYY': {'capacity': 7}, 'V': {'capacity': 30}, 'LL1': {'capacity': 20}}, 'SYYY': {'WZ8O': {'capacity': 12}, 'LL1': {'capacity': 48}}, 'WZ8O': {'XPQ': {'capacity': 8}, 'LL1': {'capacity': 22}, 'W1': {'capacity': 10}, 'Q': {'capacity': 20}, 'Z': {'capacity': 4}}, 'XPQ': {'LPCC': {'capacity': 39}, 'B5UJ': {'capacity': 21}, 'Z': {'capacity': 32}}, 'LPCC': {'LL1': {'capacity': 8}, 'B5UJ': {'capacity': 25}, 'P': {'capacity': 10}}, 'LL1': {}, 'W1': {'IPO': {'capacity': 30}, 'Q': {'capacity': 40}, 'HM': {'capacity': 21}, 'XKY4': {'capacity': 50}}, 'IPO': {'LL1': {'capacity': 18}, 'LPCC': {'capacity': 29}, 'Q': {'capacity': 18}, 'WZ8O': {'capacity': 27}}, 'V': {'WZ8O': {'capacity': 53}, 'B5UJ': {'capacity': 21}, 'XKY4': {'capacity': 18}}, 'B5UJ': {'SYYY': {'capacity': 20}, 'V': {'capacity': 8}}, 'RF': {'T': {'capacity': 5}, 'Z': {'capacity': 66}}, 'T': {'IPO': {'capacity': 111}, 'XKY4': {'capacity': 8}, 'RF': {'capacity': 11}}, 'BK5G': {'SYYY': {'capacity': 12}, 'IPO': {'capacity': 27}, 'Q': {'capacity': 7}}},28],
        [NTG05,"Z","LPCC",{'Z': {'XKY4': {'capacity': 5}, 'AN': {'capacity': 8}, 'T': {'capacity': 22}, 'P': {'capacity': 14}, 'LPCC': {'capacity': 18}, 'W1': {'capacity': 14}, 'XPQ': {'capacity': 28}}, 'XKY4': {'P': {'capacity': 12}, 'SYYY': {'capacity': 17}, 'AN': {'capacity': 18}}, 'P': {'HM': {'capacity': 14}, 'BK5G': {'capacity': 32}, 'IPO': {'capacity': 5}}, 'HM': {'Q': {'capacity': 107}, 'SYYY': {'capacity': 44}, 'B5UJ': {'capacity': 55}, 'LPCC': {'capacity': 8}, 'RF': {'capacity': 12}, 'T': {'capacity': 12}, 'P': {'capacity': 5}, 'XKY4': {'capacity': 11}}, 'Q': {'SYYY': {'capacity': 7}, 'V': {'capacity': 30}, 'LL1': {'capacity': 20}}, 'SYYY': {'WZ8O': {'capacity': 12}, 'LL1': {'capacity': 48}}, 'WZ8O': {'XPQ': {'capacity': 8}, 'LL1': {'capacity': 22}, 'W1': {'capacity': 10}, 'Q': {'capacity': 20}}, 'XPQ': {'LPCC': {'capacity': 39}, 'B5UJ': {'capacity': 21}}, 'LPCC': {}, 'LL1': {'IPO': {'capacity': 33}}, 'IPO': {'LPCC': {'capacity': 29}, 'WZ8O': {'capacity': 27}, 'Q': {'capacity': 18}}, 'W1': {'IPO': {'capacity': 30}, 'Q': {'capacity': 40}, 'HM': {'capacity': 21}, 'XKY4': {'capacity': 50}}, 'V': {'WZ8O': {'capacity': 53}, 'B5UJ': {'capacity': 21}, 'XKY4': {'capacity': 18}}, 'B5UJ': {'SYYY': {'capacity': 20}, 'V': {'capacity': 8}}, 'RF': {'T': {'capacity': 5}}, 'T': {'AN': {'capacity': 9}, 'IPO': {'capacity': 111}, 'XKY4': {'capacity': 8}}, 'AN': {'B5UJ': {'capacity': 13}}, 'BK5G': {'SYYY': {'capacity': 12}, 'IPO': {'capacity': 27}, 'Q': {'capacity': 7}}},91],
        [NTG05,"XKY4","IPO",{'XKY4': {'P': {'capacity': 12}, 'SYYY': {'capacity': 17}, 'AN': {'capacity': 18}}, 'P': {'HM': {'capacity': 14}, 'BK5G': {'capacity': 32}, 'IPO': {'capacity': 5}, 'Z': {'capacity': 39}}, 'HM': {'Q': {'capacity': 107}, 'SYYY': {'capacity': 44}, 'B5UJ': {'capacity': 55}, 'LPCC': {'capacity': 8}, 'RF': {'capacity': 12}, 'T': {'capacity': 12}, 'P': {'capacity': 5}}, 'Q': {'SYYY': {'capacity': 7}, 'V': {'capacity': 30}, 'LL1': {'capacity': 20}}, 'SYYY': {'WZ8O': {'capacity': 12}, 'LL1': {'capacity': 48}}, 'WZ8O': {'XPQ': {'capacity': 8}, 'Z': {'capacity': 4}, 'LL1': {'capacity': 22}, 'W1': {'capacity': 10}, 'Q': {'capacity': 20}}, 'XPQ': {'Z': {'capacity': 32}, 'LPCC': {'capacity': 39}, 'B5UJ': {'capacity': 21}}, 'Z': {'T': {'capacity': 22}, 'LPCC': {'capacity': 18}, 'W1': {'capacity': 14}, 'XPQ': {'capacity': 28}, 'AN': {'capacity': 8}, 'P': {'capacity': 14}}, 'T': {'IPO': {'capacity': 111}, 'AN': {'capacity': 9}, 'RF': {'capacity': 11}}, 'IPO': {}, 'LPCC': {'LL1': {'capacity': 8}, 'B5UJ': {'capacity': 25}, 'P': {'capacity': 10}}, 'LL1': {'IPO': {'capacity': 33}}, 'W1': {'IPO': {'capacity': 30}, 'Q': {'capacity': 40}, 'HM': {'capacity': 21}}, 'V': {'WZ8O': {'capacity': 53}, 'B5UJ': {'capacity': 21}}, 'AN': {'B5UJ': {'capacity': 13}, 'Z': {'capacity': 15}}, 'B5UJ': {'SYYY': {'capacity': 20}, 'V': {'capacity': 8}}, 'RF': {'T': {'capacity': 5}, 'Z': {'capacity': 66}}, 'BK5G': {'SYYY': {'capacity': 12}, 'IPO': {'capacity': 27}, 'Q': {'capacity': 7}}},47],
        [NTG05,"WZ8O","V",{'WZ8O': {'XPQ': {'capacity': 8}, 'Z': {'capacity': 4}, 'LL1': {'capacity': 22}, 'W1': {'capacity': 10}, 'Q': {'capacity': 20}}, 'XPQ': {'Z': {'capacity': 32}, 'LPCC': {'capacity': 39}, 'B5UJ': {'capacity': 21}}, 'Z': {'XKY4': {'capacity': 5}, 'AN': {'capacity': 8}, 'T': {'capacity': 22}, 'P': {'capacity': 14}, 'LPCC': {'capacity': 18}, 'W1': {'capacity': 14}, 'XPQ': {'capacity': 28}}, 'XKY4': {'P': {'capacity': 12}, 'SYYY': {'capacity': 17}, 'AN': {'capacity': 18}}, 'P': {'HM': {'capacity': 14}, 'BK5G': {'capacity': 32}, 'IPO': {'capacity': 5}, 'Z': {'capacity': 39}}, 'HM': {'Q': {'capacity': 107}, 'SYYY': {'capacity': 44}, 'B5UJ': {'capacity': 55}, 'LPCC': {'capacity': 8}, 'RF': {'capacity': 12}, 'T': {'capacity': 12}, 'XKY4': {'capacity': 11}, 'P': {'capacity': 5}}, 'Q': {'SYYY': {'capacity': 7}, 'V': {'capacity': 30}, 'LL1': {'capacity': 20}}, 'SYYY': {'LL1': {'capacity': 48}}, 'LL1': {'IPO': {'capacity': 33}}, 'IPO': {'LPCC': {'capacity': 29}, 'Q': {'capacity': 18}}, 'LPCC': {'B5UJ': {'capacity': 25}, 'LL1': {'capacity': 8}, 'P': {'capacity': 10}}, 'B5UJ': {'V': {'capacity': 8}, 'SYYY': {'capacity': 20}}, 'V': {}, 'RF': {'T': {'capacity': 5}, 'Z': {'capacity': 66}}, 'T': {'AN': {'capacity': 9}, 'IPO': {'capacity': 111}, 'XKY4': {'capacity': 8}, 'RF': {'capacity': 11}}, 'AN': {'B5UJ': {'capacity': 13}, 'Z': {'capacity': 15}}, 'BK5G': {'SYYY': {'capacity': 12}, 'IPO': {'capacity': 27}, 'Q': {'capacity': 7}}, 'W1': {'HM': {'capacity': 21}, 'IPO': {'capacity': 30}, 'XKY4': {'capacity': 50}, 'Q': {'capacity': 40}}},38],
        [NTG05,"XKY4","T",{'XKY4': {'P': {'capacity': 12}, 'SYYY': {'capacity': 17}, 'AN': {'capacity': 18}}, 'P': {'HM': {'capacity': 14}, 'BK5G': {'capacity': 32}, 'IPO': {'capacity': 5}, 'Z': {'capacity': 39}}, 'HM': {'Q': {'capacity': 107}, 'SYYY': {'capacity': 44}, 'B5UJ': {'capacity': 55}, 'LPCC': {'capacity': 8}, 'RF': {'capacity': 12}, 'T': {'capacity': 12}, 'P': {'capacity': 5}}, 'Q': {'SYYY': {'capacity': 7}, 'V': {'capacity': 30}, 'LL1': {'capacity': 20}}, 'SYYY': {'WZ8O': {'capacity': 12}, 'LL1': {'capacity': 48}}, 'WZ8O': {'XPQ': {'capacity': 8}, 'Z': {'capacity': 4}, 'W1': {'capacity': 10}, 'LL1': {'capacity': 22}, 'Q': {'capacity': 20}}, 'XPQ': {'Z': {'capacity': 32}, 'LPCC': {'capacity': 39}, 'B5UJ': {'capacity': 21}}, 'Z': {'T': {'capacity': 22}, 'W1': {'capacity': 14}, 'AN': {'capacity': 8}, 'LPCC': {'capacity': 18}, 'XPQ': {'capacity': 28}, 'P': {'capacity': 14}}, 'T': {}, 'LL1': {'IPO': {'capacity': 33}}, 'IPO': {'WZ8O': {'capacity': 27}, 'LPCC': {'capacity': 29}, 'Q': {'capacity': 18}}, 'LPCC': {'B5UJ': {'capacity': 25}, 'LL1': {'capacity': 8}, 'P': {'capacity': 10}}, 'B5UJ': {'V': {'capacity': 8}, 'SYYY': {'capacity': 20}}, 'V': {'WZ8O': {'capacity': 53}, 'B5UJ': {'capacity': 21}}, 'RF': {'T': {'capacity': 5}, 'Z': {'capacity': 66}}, 'BK5G': {'SYYY': {'capacity': 12}, 'IPO': {'capacity': 27}, 'Q': {'capacity': 7}}, 'W1': {'HM': {'capacity': 21}, 'IPO': {'capacity': 30}, 'Q': {'capacity': 40}}, 'AN': {'B5UJ': {'capacity': 13}, 'Z': {'capacity': 15}}},39],        
      ])
    def test_base(self,ntg,s,t,e_net,e_val_f):
        var_name = get_var_name(ntg)
        net,val_f,f,X,cut = flow_analysis(ntg,s,t)
        e_net_g = nx.from_dict_of_dicts(e_net,create_using=nx.DiGraph)
        self.assertEqual(val_f, e_val_f, f"Grafo: {var_name} para {s} e {t} - valor do fluxo")
        self.assertCountEqual(net.nodes, e_net_g.nodes, f"Grafo: {var_name} para {s} e {t} - nodes")  
        self.assertCountEqual(net.edges.data('capacity'), e_net_g.edges.data('capacity'), f"Grafo: {var_name} para {s} e {t} - capacidade")
        self.assertTrue(is_valid_flow(net, f, s, t, val_f), f"Grafo: {var_name} para {s} e {t} - fluxo válido")
        self.assertTrue(is_feasible_flow(net, f), f"Grafo: {var_name} para {s} e {t} - fluxo viável")
        self.assertTrue(all(x in net.nodes for x in X),f"Grafo: {var_name} para {s} e {t} - X válido")
        self.assertTrue(sum([f[u][v] for u,v in cut])==val_f,f"Grafo: {var_name} para {s} e {t} - capacidade corte mínimo = fluxo máximo")

    def test_None(self):
        self.assertIsNone(flow_analysis(None,'A','H'))
        self.assertIsNone(flow_analysis(NTG01,None,'H'))
        self.assertIsNone(flow_analysis(NTG01,'A',None))

    def test_null(self):
        self.assertIsNone(flow_analysis(nx.DiGraph(),'A','H'))

    def test_Invalid(self):
        self.assertIsNone(flow_analysis(NTG01,'X','H'))
        self.assertIsNone(flow_analysis(NTG01,'A','X'))
        self.assertIsNone(flow_analysis(NTG01,'A','A'))

if __name__ == '__main__':
    unittest.main(verbosity=2)