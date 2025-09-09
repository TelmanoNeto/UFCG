############################
# Execute no terminal: python -m unittest test/test_Q01.py

import unittest
import networkx as nx
from parameterized import parameterized
from src.Q01 import traffic_jam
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

class Test_traffic_jam (unittest.TestCase):
    @parameterized.expand([
        [NTG01,[],[],[]],
        [NTG01,['D', 'F', 'H'],[('F', 'H'), ('H', 'D'), ('D', 'F')],[('E', 'H'), ('A', 'D'), ('C', 'D')]],
        [NTG01,['E'],[],[('C', 'E')]],
        [NTG01,['E', 'F', 'A', 'D'],[('D', 'F'), ('F', 'A'), ('A', 'D')],[('C', 'D'), ('H', 'D'), ('C', 'E'), ('B', 'A')]],
        [NTG01,['C', 'E', 'H'],[('C', 'E'), ('E', 'H')],[('F', 'H'), ('B', 'C'), ('G', 'C')]],
        [NTG01,['F', 'C', 'E'],[('C', 'E')],[('D', 'F'), ('B', 'C'), ('G', 'C')]],
        [NTG01,['D'],[],[('C', 'D'), ('A', 'D'), ('H', 'D')]],
        [NTG01,['H'],[],[('F', 'H'), ('E', 'H')]],
        [NTG01,['H', 'F', 'D', 'G'],[('F', 'H'), ('D', 'F'), ('H', 'D')],[('C', 'D'), ('A', 'D'), ('E', 'G'), ('A', 'G'), ('E', 'H')]],
        [NTG01,['F', 'E', 'H'],[('F', 'H'), ('E', 'H')],[('D', 'F'), ('C', 'E')]],
        [NTG01,['F'],[],[('D', 'F')]],
        [NTG01,['B', 'H'],[],[('A', 'B'), ('F', 'H'), ('E', 'H')]],
        [NTG02,['B', 'PPY1'],[('PPY1', 'B')],[('W', 'B'), ('T', 'PPY1'), ('W', 'PPY1')]],
        [NTG02,['PPY1', 'C3E8'],[],[('G', 'C3E8'), ('T', 'PPY1'), ('W', 'PPY1')]],
        [NTG02,['W', 'OI', 'XM'],[('XM', 'OI'), ('OI', 'XM')],[('G', 'XM'), ('C3E8', 'XM'), ('NZCNR', 'W')]],
        [NTG02,['PPY1', 'X7YD', 'B'],[('PPY1', 'B')],[('OI', 'X7YD'), ('W', 'B'), ('T', 'PPY1'), ('W', 'PPY1')]],
        [NTG02,['G', 'T', 'C3E8', 'W'],[('W', 'G'), ('G', 'T'), ('G', 'C3E8')],[('PPY1', 'G'), ('B', 'G'), ('XM', 'G'), ('NZCNR', 'G'), ('NZCNR', 'T'), ('X7YD', 'T'), ('NZCNR', 'W')]],
        [NTG02,['OI', 'B', 'G'],[('B', 'G')],[('PPY1', 'G'), ('XM', 'G'), ('W', 'G'), ('NZCNR', 'G'), ('XM', 'OI'), ('PPY1', 'B'), ('W', 'B')]],
        [NTG02,['T'],[],[('NZCNR', 'T'), ('G', 'T'), ('X7YD', 'T')]],
        [NTG02,['PPY1', 'OI', 'XM', 'C3E8'],[('XM', 'OI'), ('OI', 'XM'), ('C3E8', 'XM')],[('G', 'XM'), ('G', 'C3E8'), ('T', 'PPY1'), ('W', 'PPY1')]],
        [NTG02,['OI', 'C3E8'],[],[('XM', 'OI'), ('G', 'C3E8')]],
        [NTG02,['W', 'OI'],[],[('XM', 'OI'), ('NZCNR', 'W')]],
        [NTG03,['AH'],[],[('YMOOG', 'AH'), ('Y', 'AH'), ('RZ', 'AH')]],
        [NTG03,['RK', 'YMOOG', 'V', 'Y'],[('RK', 'YMOOG'), ('V', 'YMOOG'), ('Y', 'V')],[('O0Y', 'RK'), ('N4XYA', 'RK'), ('O0Y', 'YMOOG'), ('O0Y', 'Y'), ('AH', 'V'), ('G', 'V'), ('N4XYA', 'V'), ('YZ7', 'V')]],
        [NTG03,['RK', 'Y'],[],[('O0Y', 'RK'), ('N4XYA', 'RK'), ('O0Y', 'Y')]],
        [NTG03,['N4XYA', 'O0Y', 'G'],[('G', 'N4XYA')],[('RZ', 'N4XYA'), ('Y', 'O0Y'), ('YZ7', 'O0Y'), ('V', 'G'), ('Y', 'G')]],
        [NTG03,['N4XYA', 'AH'],[],[('G', 'N4XYA'), ('RZ', 'N4XYA'), ('YMOOG', 'AH'), ('Y', 'AH'), ('RZ', 'AH')]],
        [NTG04,['GFV', 'SL8CK', 'FY9', 'EDK'],[('SL8CK', 'GFV'), ('EDK', 'FY9'), ('FY9', 'EDK')],[('WS', 'EDK'), ('V3B', 'SL8CK'), ('RW7', 'SL8CK'), ('WS', 'SL8CK'), ('WS', 'GFV')]],
        [NTG04,['V3B'],[],[('GFV', 'V3B'), ('K0', 'V3B'), ('SL8CK', 'V3B')]],
        [NTG04,['RW7', 'GFV'],[],[('SL8CK', 'RW7'), ('SL8CK', 'GFV'), ('WS', 'GFV')]],
        [NTG04,['TY3'],[],[('VC9', 'TY3'), ('V3B', 'TY3')]],
        [NTG04,['V3B', 'GFV', 'FY9'],[('GFV', 'V3B')],[('EDK', 'FY9'), ('K0', 'V3B'), ('SL8CK', 'V3B'), ('SL8CK', 'GFV'), ('WS', 'GFV')]],
        [NTG05,['LPCC'],[],[('Z', 'LPCC'), ('IPO', 'LPCC'), ('HM', 'LPCC'), ('XPQ', 'LPCC')]],
        [NTG05,['IPO'],[],[('W1', 'IPO'), ('P', 'IPO'), ('LL1', 'IPO'), ('BK5G', 'IPO'), ('T', 'IPO')]],
        [NTG05,['XKY4', 'BK5G', 'HM', 'B5UJ'],[('HM', 'XKY4'), ('HM', 'B5UJ')],[('V', 'B5UJ'), ('AN', 'B5UJ'), ('XPQ', 'B5UJ'), ('LPCC', 'B5UJ'), ('P', 'HM'), ('W1', 'HM'), ('Z', 'XKY4'), ('T', 'XKY4'), ('V', 'XKY4'), ('W1', 'XKY4'), ('P', 'BK5G')]],
        [NTG05,['B5UJ', 'XKY4', 'SYYY'],[('B5UJ', 'SYYY'), ('XKY4', 'SYYY')],[('V', 'B5UJ'), ('AN', 'B5UJ'), ('HM', 'B5UJ'), ('XPQ', 'B5UJ'), ('LPCC', 'B5UJ'), ('Z', 'XKY4'), ('T', 'XKY4'), ('V', 'XKY4'), ('HM', 'XKY4'), ('W1', 'XKY4'), ('Q', 'SYYY'), ('BK5G', 'SYYY'), ('HM', 'SYYY')]],
        [NTG05,['BK5G'],[],[('P', 'BK5G')]],
        [NTG06,['CLHH', 'KK', 'O0', 'I3R', 'MYRVD', 'S', 'MC'],[('KK', 'O0')],[('M', 'MC'), ('SYQ', 'MC'), ('XTTQ', 'CLHH'), ('QP0', 'CLHH'), ('YMOJ', 'CLHH'), ('P', 'CLHH'), ('WD', 'KK'), ('G', 'KK'), ('JY2', 'KK'), ('JT', 'S'), ('TR', 'MYRVD'), ('S6IY', 'MYRVD'), ('YMOJ', 'I3R'), ('M', 'I3R'), ('VBS0I', 'I3R'), ('S6IY', 'I3R'), ('VBS0I', 'O0'), ('L6R', 'O0'), ('XJQXZ', 'O0')]],      
        [NTG06,['XJQXZ', 'IV', 'D2L', 'ETH', 'WD', 'TR', 'YMOJ', 'EKQI', 'C3PM'],[('XJQXZ', 'WD'), ('XJQXZ', 'EKQI'), ('TR', 'EKQI'), ('XJQXZ', 'C3PM')],[('QP0', 'IV'), ('JT', 'IV'), ('I3R', 'IV'), ('JY2', 'IV'), ('S6IY', 'IV'), ('J4', 'EKQI'), ('M', 'EKQI'), ('JT', 'EKQI'), ('VYXB2', 'EKQI'), ('KD', 'EKQI'), ('Y', 'XJQXZ'), ('L6R', 'XJQXZ'), ('CLHH', 'XJQXZ'), ('G', 'XJQXZ'), ('O', 'XJQXZ'), ('XTTQ', 'YMOJ'), ('O', 'YMOJ'), ('L', 'YMOJ'), ('KD', 'YMOJ'), ('KK', 'D2L'), ('JY2', 'D2L'), ('O0', 'D2L'), ('VYXB2', 'D2L'), ('GR8BU', 'D2L'), ('JT', 'D2L'), ('KD', 'D2L'), ('M2N', 'ETH'), ('CLHH', 'ETH'), ('G22P', 'ETH'), ('T', 'C3PM'), ('Y', 'C3PM'), ('CLHH', 'C3PM'), ('G22P', 'C3PM'), ('G22P', 'TR'), ('G', 'TR'), ('O0', 'WD'), ('J2VL', 'WD'), ('SGN7L', 'WD'), ('Q6V7', 'WD'), ('MYRVD', 'WD')]],
        [NTG06,['O', 'VEQ', 'L6R', 'Q6V7', 'Y'],[('L6R', 'O'), ('Y', 'VEQ'), ('O', 'Q6V7')],[('L', 'VEQ'), ('M2N', 'L6R'), ('JT', 'L6R'), ('T', 'L6R'), ('I', 'Y'), ('MC', 'Y'), ('IV', 'Y'), ('QS', 'Y'), ('S', 'Y'), ('J2VL', 'Y'), ('XTTQ', 'Y'), ('J4', 'Y'), ('S6IY', 'Y'), ('O0', 'Y'), ('T', 'Q6V7'), ('VBS0I', 'Q6V7'), ('N', 'Q6V7'), ('I', 'O'), ('L', 'O'), ('QS', 'O')]],
        [NTG06,['KK', 'VBS0I', 'G', 'ETH', 'SGN7L', 'YMOJ', 'ORL'],[('G', 'KK'), ('VBS0I', 'G')],[('WD', 'KK'), ('JY2', 'KK'), ('N', 'VBS0I'), ('XJQXZ', 'VBS0I'), ('GR8BU', 'VBS0I'), ('M', 'VBS0I'), ('L', 'G'), ('XTTQ', 'YMOJ'), ('O', 'YMOJ'), ('L', 'YMOJ'), ('KD', 'YMOJ'), ('QS', 'SGN7L'), ('JY2', 'SGN7L'), ('I3R', 'SGN7L'), ('O0', 'SGN7L'), ('J2VL', 'SGN7L'), ('M2N', 'ETH'), ('CLHH', 'ETH'), ('G22P', 'ETH'), ('S6IY', 'ORL'), ('EKQI', 'ORL'), ('MYRVD', 'ORL'), ('JT', 'ORL')]],
        [NTG06,['VQ', 'MYRVD', 'YMOJ', 'VYXB2', 'EKQI', 'P'],[('MYRVD', 'VYXB2'), ('VYXB2', 'EKQI')],[('ATAO', 'VYXB2'), ('QS', 'VYXB2'), ('G22P', 'VYXB2'), ('MC', 'P'), ('N', 'P'), ('CLHH', 'P'), ('D2L', 'P'), ('N', 'VQ'), ('TR', 'MYRVD'), ('S6IY', 'MYRVD'), ('XTTQ', 'YMOJ'), ('O', 'YMOJ'), ('L', 'YMOJ'), ('KD', 'YMOJ'), ('J4', 'EKQI'), ('TR', 'EKQI'), ('M', 'EKQI'), ('XJQXZ', 'EKQI'), ('JT', 'EKQI'), ('KD', 'EKQI')]],
        [NTG07,['SH6K', 'W0V', 'T8A', 'O7', 'I2'],[],[('A', 'W0V'), ('VZ1V1', 'O7'), ('HWU4F', 'O7'), ('HFOE', 'O7'), ('X', 'O7'), ('OT5KT', 'O7'), ('TO1S0', 'O7'), ('RQ1CX', 'I2'), ('IZ5S', 'I2'), ('FDL', 'I2'), ('HFOE', 'I2'), ('T6RYT', 'SH6K'), ('RQ1CX', 'SH6K'), ('D5XQ', 'SH6K'), ('K', 'SH6K'), ('HFOE', 'T8A'), ('T3T', 'T8A'), ('Z', 'T8A'), ('TISM', 'T8A')]],
        [NTG07,['W2', 'Z3OE9', 'KT2C', 'WBQ', 'GK', 'RQ1CX'],[('WBQ', 'Z3OE9'), ('Z3OE9', 'WBQ'), ('KT2C', 'RQ1CX')],[('O14', 'GK'), ('E', 'GK'), ('B4K3I', 'GK'), ('C53', 'GK'), ('D82RD', 'GK'), ('I2', 'GK'), ('N3O7', 'GK'), ('J', 'GK'), ('DWQYV', 'GK'), ('OQ', 'GK'), ('U', 'RQ1CX'), ('T6RYT', 'RQ1CX'), ('K', 'RQ1CX'), ('C621', 'RQ1CX'), ('HZ', 'RQ1CX'), ('P64', 'W2'), ('A4EY', 'W2'), ('EHAMP', 'W2'), ('T8A', 'W2'), ('CH', 'W2'), ('PGZ', 'W2'), ('ZR', 'W2'), ('W1', 'W2'), ('JV4S4', 'Z3OE9'), ('L', 'Z3OE9'), ('XKF', 'Z3OE9'), ('OQ', 'Z3OE9'), ('T8A', 'WBQ'), ('XKF', 'WBQ'), ('C621', 'WBQ'), ('EBG', 'WBQ'), ('ZAK5', 'WBQ'), ('J', 'WBQ'), ('IHCOE', 'WBQ'), ('Z', 'KT2C'), ('D82RD', 'KT2C'), ('X', 'KT2C')]],
        [NTG07,['R3A', 'N5RT4', 'DZ', 'O7', 'MVZ1', 'PFWA8', 'C53'],[('PFWA8', 'R3A'), ('MVZ1', 'N5RT4')],[('XKF', 'C53'), ('B4K3I', 'C53'), ('ZR', 'C53'), ('Z3OE9', 'C53'), ('OD1WT', 'C53'), ('KJL', 'C53'), ('W2', 'DZ'), ('I2', 'DZ'), ('SH6K', 'DZ'), ('VZ1V1', 'DZ'), ('HUK', 'DZ'), ('PX5', 'DZ'), ('D82RD', 'PFWA8'), ('TFO6', 'PFWA8'), ('HZ', 'PFWA8'), ('R85', 'PFWA8'), ('W0V', 'PFWA8'), ('VZ1V1', 'PFWA8'), ('W0V', 'N5RT4'), ('WG', 'N5RT4'), ('JV4S4', 'N5RT4'), ('OT5KT', 'N5RT4'), ('ZAK5', 'N5RT4'), ('D82RD', 'N5RT4'), ('IHCOE', 'N5RT4'), ('DD11', 'N5RT4'), ('XKF', 'N5RT4'), ('VZ1V1', 'O7'), ('HWU4F', 'O7'), ('HFOE', 'O7'), ('X', 'O7'), ('OT5KT', 'O7'), ('TO1S0', 'O7'), ('J', 'MVZ1'), ('IZ5S', 'MVZ1'), ('PWM', 'R3A'), ('U', 'R3A'), ('T6RYT', 'R3A')]],
        [NTG07,['W0V', 'B4K3I', 'HZ', 'VZ1V1', 'WG', 'O7', 'EH', 'R85', 'MVZ1'],[('VZ1V1', 'HZ'), ('VZ1V1', 'O7'), ('B4K3I', 'EH')],[('A', 'W0V'), ('T6RYT', 'B4K3I'), ('OD1WT', 'EH'), ('D5XQ', 'EH'), ('N3LS', 'EH'), ('E', 'EH'), ('C', 'EH'), ('K', 'R85'), ('HWU4F', 'O7'), ('HFOE', 'O7'), ('X', 'O7'), ('OT5KT', 'O7'), ('TO1S0', 'O7'), ('A', 'HZ'), ('D', 'HZ'), ('EKSL', 'HZ'), ('HRV', 'HZ'), ('PGZ', 'HZ'), ('U7', 'HZ'), ('KT2C', 'HZ'), ('GK', 'HZ'), ('J', 'MVZ1'), ('IZ5S', 'MVZ1'), ('R3A', 'VZ1V1'), ('A4EY', 'VZ1V1'), ('Z3OE9', 'VZ1V1'), ('RQ1CX', 'VZ1V1'), ('D', 'VZ1V1'), ('R6S', 'VZ1V1'), ('EKSL', 'WG'), ('D', 'WG'), ('U', 'WG'), ('ZAK5', 'WG')]],
        [NTG07,['G', 'W0V', 'N73', 'SH6K', 'Z', 'R3A', 'M7', 'AGQO'],[('AGQO', 'G'), ('Z', 'M7'), ('Z', 'AGQO')],[('A', 'W0V'), ('B', 'M7'), ('WBQ', 'M7'), ('D', 'M7'), ('OT5KT', 'M7'), ('N5SX', 'M7'), ('T6RYT', 'G'), ('I0NSL', 'G'), ('VZ1V1', 'G'), ('D82RD', 'G'), ('N5RT4', 'Z'), ('T3T', 'Z'), ('EH', 'N73'), ('IZ5S', 'N73'), ('C', 'N73'), ('RQ1CX', 'N73'), ('O7', 'N73'), ('K', 'N73'), ('JV6SJ', 'N73'), ('T6RYT', 'SH6K'), ('RQ1CX', 'SH6K'), ('D5XQ', 'SH6K'), ('K', 'SH6K'), ('PWM', 'R3A'), ('PFWA8', 'R3A'), ('U', 'R3A'), ('T6RYT', 'R3A'), ('MRNQ', 'AGQO'), ('C621', 'AGQO'), ('DQ', 'AGQO')]],
        ])
    def test_base(self,ntg,p_list,e_heavy_traffic,e_upstream):
        var_name = get_var_name(ntg)
        heavy_traffic, upstream = traffic_jam(ntg, p_list)
        self.assertCountEqual(heavy_traffic, e_heavy_traffic, f"Grafo: {var_name} para {p_list} heavy traffic")
        self.assertCountEqual(upstream, e_upstream, f"Grafo: {var_name} para {p_list} upstream")
    
    def test_None(self):
        self.assertIsNone(traffic_jam(None,['A']))
        self.assertIsNone(traffic_jam(NTG01,None))
    
    def test_null(self):
        self.assertIsNone(traffic_jam(nx.DiGraph(),[]))

    def test_Invalid(self):
        self.assertIsNone(traffic_jam(NTG01,['A','W']))

if __name__ == '__main__':
    unittest.main(verbosity=2)