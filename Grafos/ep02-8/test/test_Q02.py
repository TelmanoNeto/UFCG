############################
# Execute no terminal: python -m unittest test/test_Q02.py

import unittest
import networkx as nx
from parameterized import parameterized
from src.Q02 import articulation_points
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

class Test_articulation_points (unittest.TestCase):
    @parameterized.expand([
        [NTG01,"residential",['A', 'D']],
        [NTG01,"commercial",[]],
        [NTG01,"intersection",['C', 'F']],
        [NTG01,"park",[]],
        [NTG01,"school",[]],
        [NTG01,"hospital",[]],
        [NTG01,"mall",[]],
        [NTG02,"residential",['G']],
        [NTG02,"commercial",['T']],
        [NTG02,"intersection",['NZCNR']],
        [NTG02,"park",['PPY1', 'OI']],
        [NTG02,"school",[]],
        [NTG02,"hospital",[]],
        [NTG02,"mall",['XM']],
        [NTG03,"residential",[]],
        [NTG03,"commercial",[]],
        [NTG03,"intersection",['YZ7', 'V']],
        [NTG03,"park",[]],
        [NTG03,"school",[]],
        [NTG03,"hospital",[]],
        [NTG03,"mall",['O0Y']],
        [NTG04,"residential",['EDK', 'V3B', 'SL8CK']],
        [NTG04,"commercial",[]],
        [NTG04,"intersection",['TY3']],
        [NTG04,"park",[]],
        [NTG04,"school",['WS']],
        [NTG04,"hospital",[]],
        [NTG04,"mall",['K0']],
        [NTG05,"residential",[]],
        [NTG05,"commercial",['IPO']],
        [NTG05,"intersection",[]],
        [NTG05,"park",[]],
        [NTG05,"school",['P']],
        [NTG05,"hospital",[]],
        [NTG05,"mall",[]],
        [NTG06,"residential",['N', 'M']],
        [NTG06,"commercial",['TR']],
        [NTG06,"intersection",[]],
        [NTG06,"park",[]],
        [NTG06,"school",['KK', 'JT']],
        [NTG06,"hospital",['M2N', 'J4']],
        [NTG06,"mall",[]],
        [NTG07,"residential",['KYI']],
        [NTG07,"commercial",[]],
        [NTG07,"intersection",['D', 'L5']],
        [NTG07,"park",[]],
        [NTG07,"school",[]],
        [NTG07,"hospital",['A', 'DZ', 'EHAMP', 'K']],
        [NTG07,"mall",['C621', 'T6RYT']]
        ])
    def test_base(self,ntg,t,expected_result):
        var_name = get_var_name(ntg)
        result = articulation_points(ntg,t)
        self.assertCountEqual(result,expected_result,f"Grafo: {var_name} type {t}")
    
    def test_None(self):
        self.assertIsNone(articulation_points(None,'residential'))
        self.assertIsNone(articulation_points(NTG01,None))
    
    def test_null(self):
        self.assertIsNone(articulation_points(nx.DiGraph(),'residential'))

    def test_Invalid(self):
        self.assertIsNone(articulation_points(NTG01,'beach'))

if __name__ == '__main__':
    unittest.main(verbosity=2)
