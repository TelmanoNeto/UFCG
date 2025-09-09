############################
# Execute no terminal: python -m unittest test/test_Q02.py

import unittest
import networkx as nx
from parameterized import parameterized
from src.Q02 import best_composite_path

# Test Data
NTG01 = nx.DiGraph()
NTG01.add_nodes_from([('A', {'Node': 'A', 'Type': 'residential', 'Coordinates': '(0, 0)'}), ('B', {'Node': 'B', 'Type': 'commercial', 'Coordinates': '(1, 2)'}), ('C', {'Node': 'C', 'Type': 'intersection', 'Coordinates': '(2, 1)'}), ('D', {'Node': 'D', 'Type': 'residential', 'Coordinates': '(3, 3)'}), ('E', {'Node': 'E', 'Type': 'commercial', 'Coordinates': '(4, 2)'}), ('F', {'Node': 'F', 'Type': 'industrial', 'Coordinates': '(5, 1)'}), ('G', {'Node': 'G', 'Type': 'park', 'Coordinates': '(2, 4)'}), ('H', {'Node': 'H', 'Type': 'school', 'Coordinates': '(3, 0)'})])
NTG01.add_edges_from([('A', 'B', {'Source': 'A', 'Target': 'B', 'Distance': 5, 'Travel_Time': 10, 'Speed_Limit': 50, 'Traffic_Level': 1}), ('A', 'D', {'Source': 'A', 'Target': 'D', 'Distance': 10, 'Travel_Time': 15, 'Speed_Limit': 60, 'Traffic_Level': 1}), ('A', 'G', {'Source': 'A', 'Target': 'G', 'Distance': 12, 'Travel_Time': 20, 'Speed_Limit': 70, 'Traffic_Level': 1}), ('B', 'C', {'Source': 'B', 'Target': 'C', 'Distance': 3, 'Travel_Time': 5, 'Speed_Limit': 30, 'Traffic_Level': 5}), ('B', 'A', {'Source': 'B', 'Target': 'A', 'Distance': 5, 'Travel_Time': 10, 'Speed_Limit': 50, 'Traffic_Level': 1}), ('C', 'D', {'Source': 'C', 'Target': 'D', 'Distance': 4, 'Travel_Time': 8, 'Speed_Limit': 40, 'Traffic_Level': 10}), ('C', 'E', {'Source': 'C', 'Target': 'E', 'Distance': 7, 'Travel_Time': 12, 'Speed_Limit': 45, 'Traffic_Level': 5}), ('D', 'F', {'Source': 'D', 'Target': 'F', 'Distance': 6, 'Travel_Time': 14, 'Speed_Limit': 35, 'Traffic_Level': 10}), ('E', 'G', {'Source': 'E', 'Target': 'G', 'Distance': 4, 'Travel_Time': 8, 'Speed_Limit': 40, 'Traffic_Level': 5}), ('E', 'H', {'Source': 'E', 'Target': 'H', 'Distance': 9, 'Travel_Time': 18, 'Speed_Limit': 50, 'Traffic_Level': 10}), ('F', 'H', {'Source': 'F', 'Target': 'H', 'Distance': 8, 'Travel_Time': 16, 'Speed_Limit': 55, 'Traffic_Level': 10}), ('F', 'A', {'Source': 'F', 'Target': 'A', 'Distance': 11, 'Travel_Time': 22, 'Speed_Limit': 60, 'Traffic_Level': 5}), ('G', 'C', {'Source': 'G', 'Target': 'C', 'Distance': 2, 'Travel_Time': 3, 'Speed_Limit': 25, 'Traffic_Level': 1}), ('H', 'D', {'Source': 'H', 'Target': 'D', 'Distance': 3, 'Travel_Time': 6, 'Speed_Limit': 30, 'Traffic_Level': 5})])

# Recupera o nome da variável global para identificar dados do teste que falha
def get_var_name(var):
    for name, value in globals().items():
        if value is var:
            return name

class Test_best_composite_path (unittest.TestCase):
    @parameterized.expand([
        [NTG01,'A','H',{'Distance': 0.3,'Travel_Time': 0.4,'Speed_Limit': 0.2,'Traffic_Level': 0.1},[['A', 'D', 'F', 'H']]],
        [NTG01,'A','H',{'Distance': 0.1,'Travel_Time': 0.1,'Speed_Limit': 0.1,'Traffic_Level': 0.7},[['A', 'G', 'C', 'E', 'H']]],
        [NTG01,'A','H',{'Distance': 0.8,'Travel_Time': 0.1,'Speed_Limit': 0.1,'Traffic_Level': 0.0},[['A', 'B', 'C', 'E', 'H']]],
        ])
    def test_base(self,ntg,s,t,attr_w,expected_result):
        var_name = get_var_name(ntg)
        best_paths = best_composite_path(ntg,s,t,attr_w)
        self.assertCountEqual(best_paths,expected_result,f"Grafo: {var_name} de {s} para {t} com peso {attr_w}")
    
    def test_None(self):
        self.assertIsNone(best_composite_path(None,'A','B',{'Distance': 0.3,'Travel_Time': 0.4,'Speed_Limit': 0.2,'Traffic_Level': 0.1}))
        self.assertIsNone(best_composite_path(NTG01,None,'B',{'Distance': 0.3,'Travel_Time': 0.4,'Speed_Limit': 0.2,'Traffic_Level': 0.1}))
        self.assertIsNone(best_composite_path(NTG01,'A',None,{'Distance': 0.3,'Travel_Time': 0.4,'Speed_Limit': 0.2,'Traffic_Level': 0.1}))
        self.assertIsNone(best_composite_path(NTG01,'A','B',None))
    
    def test_Invalid(self):
        self.assertIsNone(best_composite_path(nx.DiGraph(),'A','B',{'Distance': 0.3,'Travel_Time': 0.4,'Speed_Limit': 0.2,'Traffic_Level': 0.1}))
        self.assertIsNone(best_composite_path(NTG01,'Z','B',{'Distance': 0.3,'Travel_Time': 0.4,'Speed_Limit': 0.2,'Traffic_Level': 0.1}))
        self.assertIsNone(best_composite_path(NTG01,'A',0,{'Distance': 0.3,'Travel_Time': 0.4,'Speed_Limit': 0.2,'Traffic_Level': 0.1}))
        self.assertIsNone(best_composite_path(NTG01,'A','B',{'Distance': 0.3,'Travel_Time': 0.4,'Speed_Limit': 0.2}))

if __name__ == '__main__':
    unittest.main(verbosity=2)