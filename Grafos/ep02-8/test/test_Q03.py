############################
# Execute no terminal: python -m unittest test/test_Q03.py

import unittest
import networkx as nx
from parameterized import parameterized
from src.Q03 import underground_estimate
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

class Test_underground_estimate (unittest.TestCase):
    @parameterized.expand([
        [NTG01,['B', 'E', 'G', 'H', 'A'],450,{('B', 'A'):  50, ('E', 'H') : 90, ('G', 'A') : 120, ('H', 'A') : 190}],
        [NTG01,['E', 'F', 'H', 'D', 'A', 'G', 'B'],500,{('E', 'H'): 90, ('F', 'D'): 60, ('F', 'H'): 80, ('D', 'A'): 100, ('A', 'B'): 50, ('A', 'G'): 120}],
        [NTG01,['E', 'H', 'B', 'D', 'A', 'G', 'F'],500,{('E', 'H'): 90, ('H', 'F'): 80, ('B', 'A'): 50, ('D', 'A'): 100, ('D', 'F'): 60, ('A', 'G'): 120}],
        [NTG01,['E', 'B'],330,{('E', 'B'): 330}],
        [NTG01,['B', 'E', 'F', 'H', 'G', 'A', 'D'],500,{('B', 'A'): 50, ('E', 'H'): 90, ('F', 'D'): 60, ('F', 'H'): 80, ('G', 'A'): 120, ('A', 'D'): 100}],
        [NTG01,['C'],0,{}],
        [NTG01,['G', 'C', 'D'],420,{('G', 'D'): 220, ('G', 'C'): 200}],
        [NTG01,['H', 'G', 'A', 'B', 'C', 'D'],570,{('H', 'D'): 140, ('H', 'C'): 160, ('G', 'A'): 120, ('A', 'B'): 50, ('A', 'D'): 100}],
        [NTG01,['B'],0,{}],
        [NTG01,['F', 'E', 'C'],240,{('F', 'E'): 170, ('E', 'C'): 70}],
        [NTG01,['F', 'H', 'B', 'G', 'A'],360,{('F', 'A'): 110, ('F', 'H'): 80, ('B', 'A'): 50, ('G', 'A'): 120}],
        [NTG02,['XM', 'G', 'T', 'W', 'NZCNR', 'B', 'C3E8', 'X7YD'],721,{('XM', 'G'): 78, ('G', 'NZCNR'): 92, ('G', 'C3E8'): 115, ('T', 'NZCNR'): 95, ('T', 'X7YD'): 143, ('W', 'B'): 93, ('NZCNR', 'B'): 105}],
        [NTG02,['C3E8', 'T', 'PPY1', 'OI', 'X7YD'],560,{('C3E8', 'OI'): 203, ('T', 'PPY1'): 68, ('T', 'X7YD'): 143, ('OI', 'X7YD'): 146}],
        [NTG02,['C3E8', 'XM', 'W', 'X7YD', 'B', 'NZCNR', 'G', 'OI', 'PPY1'],787,{('C3E8', 'G'): 115, ('XM', 'G'): 78, ('XM', 'OI'): 69, ('W', 'B'): 93, ('X7YD', 'OI'): 146, ('B', 'NZCNR'): 105, ('NZCNR', 'G'): 92, ('G', 'PPY1'): 89}],
        [NTG02,['OI', 'PPY1', 'X7YD', 'T', 'B', 'W', 'G', 'C3E8'],779,{('OI', 'X7YD'): 146, ('PPY1', 'W'): 125, ('PPY1', 'T'): 68, ('PPY1', 'G'): 89, ('X7YD', 'T'): 143, ('B', 'W'): 93, ('G', 'C3E8'): 115}],
        [NTG02,['T', 'PPY1', 'W', 'B', 'NZCNR', 'X7YD', 'C3E8'],650,{('T', 'NZCNR'): 95, ('T', 'PPY1'): 68, ('T', 'X7YD'): 143, ('W', 'B'): 93, ('B', 'NZCNR'): 105, ('NZCNR', 'C3E8'): 146}],    
        [NTG03,['N4XYA', 'O0Y', 'YZ7', 'V', 'AH', 'YMOOG', 'RK', 'RZ', 'G'],712,{('N4XYA', 'V'): 61, ('O0Y', 'V'): 111, ('YZ7', 'RK'): 77, ('V', 'G'): 68, ('V', 'AH'): 79, ('AH', 'YMOOG'): 112, ('AH', 'RZ'): 150, ('YMOOG', 'RK'): 54}],
        [NTG03,['O0Y', 'RZ', 'V', 'N4XYA', 'YZ7', 'AH'],520,{('O0Y', 'V'): 111, ('O0Y', 'YZ7'): 119, ('RZ', 'AH'): 150, ('V', 'N4XYA'): 61, ('V', 'AH'): 79}],
        [NTG03,['N4XYA', 'V', 'AH', 'G', 'Y', 'YMOOG', 'RZ', 'O0Y', 'YZ7'],670,{('N4XYA', 'V'): 61, ('V', 'Y'): 50, ('V', 'G'): 68, ('V', 'AH'): 79, ('AH', 'YMOOG'): 112, ('AH', 'RZ'): 150, ('Y', 'O0Y'): 61, ('YMOOG', 'YZ7'): 89}],
        [NTG03,['RK', 'RZ', 'YMOOG', 'YZ7', 'O0Y', 'Y', 'V', 'AH', 'G'],651,{('RK', 'YMOOG'): 54, ('RK', 'YZ7'): 77, ('RZ', 'AH'): 150, ('YMOOG', 'AH'): 112, ('O0Y', 'Y'): 61, ('Y', 'V'): 50, ('V', 'G'): 68, ('V', 'AH'): 79}],
        [NTG03,['O0Y', 'RZ', 'Y', 'YZ7', 'AH', 'N4XYA', 'RK'],611,{('O0Y', 'YZ7'): 119, ('O0Y', 'Y'): 61, ('RZ', 'AH'): 150, ('Y', 'AH'): 93, ('Y', 'N4XYA'): 111, ('YZ7', 'RK'): 77}],
        [NTG04,['FY9', 'V3B', 'EDK', 'TY3', 'RW7', 'SL8CK', 'VC9'],638,{('FY9', 'TY3'): 121, ('FY9', 'EDK'): 60, ('V3B', 'SL8CK'): 154, ('V3B', 'VC9'): 99, ('V3B', 'TY3'): 124, ('RW7', 'SL8CK'): 80}],
        [NTG04,['EDK', 'WS', 'GFV', 'RW7', 'V3B'],389,{('EDK', 'WS'): 82, ('WS', 'GFV'): 73, ('GFV', 'V3B'): 76, ('GFV', 'RW7'): 158}],
        [NTG04,['V3B', 'K0', 'WS', 'FY9', 'VC9', 'RW7', 'SL8CK', 'EDK'],541,{('V3B', 'K0'): 75, ('V3B', 'VC9'): 99, ('K0', 'FY9'): 64, ('WS', 'SL8CK'): 81, ('WS', 'EDK'): 82, ('FY9', 'EDK'): 60, ('RW7', 'SL8CK'): 80}],
        [NTG04,['GFV', 'WS', 'EDK', 'SL8CK', 'RW7'],313,{('GFV', 'WS'): 73, ('GFV', 'SL8CK'): 78, ('WS', 'EDK'): 82, ('SL8CK', 'RW7'): 80}],
        [NTG04,['EDK', 'V3B', 'VC9', 'SL8CK', 'RW7', 'WS'],491,{('EDK', 'WS'): 82, ('V3B', 'WS'): 149, ('V3B', 'VC9'): 99, ('SL8CK', 'WS'): 81, ('SL8CK', 'RW7'): 80}],
        [NTG05,['LPCC', 'B5UJ', 'Z', 'AN', 'V', 'WZ8O', 'XPQ', 'T', 'RF', 'W1', 'LL1', 'P'],1067,{('LPCC', 'Z'): 110, ('LPCC', 'P'): 62, ('B5UJ', 'AN'): 146, ('B5UJ', 'V'): 146, ('Z', 'WZ8O'): 50, ('Z', 'W1'): 83, ('Z', 'AN'): 106, ('AN', 'T'): 127, ('WZ8O', 'LL1'): 67, ('WZ8O', 'XPQ'): 119, ('T', 'RF'): 51}],
        [NTG05,['Q', 'RF', 'XPQ', 'LL1', 'IPO', 'AN', 'HM', 'W1', 'SYYY', 'Z', 'XKY4', 'P', 'LPCC', 'T', 'BK5G'],1049,{('Q', 'BK5G'): 97, ('Q', 'IPO'): 70, ('RF', 'T'): 51, ('XPQ', 'Z'): 126, ('LL1', 'IPO'): 99, ('IPO', 'P'): 50, ('AN', 'XKY4'): 55, ('HM', 'P'): 64, ('HM', 'XKY4'): 64, ('HM', 'T'): 93, ('W1', 'Z'): 83, ('SYYY', 'BK5G'): 84, ('Z', 'XKY4'): 51, ('P', 'LPCC'): 62}],      
        [NTG05,['XPQ', 'SYYY', 'BK5G', 'XKY4', 'LPCC', 'Q', 'IPO', 'Z', 'P'],650,{('XPQ', 'Z'): 126, ('SYYY', 'BK5G'): 84, ('BK5G', 'Q'): 97, ('XKY4', 'Z'): 51, ('LPCC', 'P'): 62, ('LPCC', 'Z'): 110, ('Q', 'IPO'): 70, ('IPO', 'P'): 50}],
        [NTG05,['IPO', 'AN', 'V', 'W1', 'P', 'HM', 'WZ8O', 'BK5G', 'RF', 'XKY4', 'Z', 'LL1', 'Q', 'T', 'LPCC', 'SYYY', 'B5UJ'],1136,{('IPO', 'P'): 50, ('IPO', 'Q'): 70, ('AN', 'XKY4'): 55, ('V', 'Q'): 89, ('W1', 'Z'): 83, ('P', 'HM'): 64, ('P', 'LPCC'): 62, ('HM', 'XKY4'): 64, ('HM', 'T'): 93, ('WZ8O', 'SYYY'): 83, ('WZ8O', 'Z'): 50, ('WZ8O', 'LL1'): 67, ('BK5G', 'SYYY'): 84, ('RF', 'T'): 51, ('XKY4', 'Z'): 51, ('SYYY', 'B5UJ'): 120}],
        [NTG06,['ETH', 'VQ', 'WD', 'TR', 'JY2', 'QS', 'VYXB2', 'I', 'VBS0I', 'N', 'G', 'M', 'Y', 'T', 'P', 'O', 'I3R', 'KK', 'H1BVR', 'Q6V7', 'MYRVD', 'S6IY', 'L6R', 'IV', 'C3PM', 'EKQI', 'VEQ', 'YMOJ'],2481,{('ETH', 'S6IY'): 97, ('VQ', 'N'): 123, ('WD', 'Q6V7'): 84, ('TR', 'MYRVD'): 74, ('TR', 'EKQI'): 108, ('JY2', 'KK'): 54, ('QS', 'VYXB2'): 73, ('QS', 'O'): 62, ('VYXB2', 'H1BVR'): 56, ('VYXB2', 'MYRVD'): 110, ('I', 'G'): 78, ('I', 'I3R'): 64, ('I', 'P'): 78, ('VBS0I', 'Q6V7'): 113, ('VBS0I', 'G'): 58, ('VBS0I', 'N'): 116, ('N', 'M'): 111, ('G', 'KK'): 115, ('Y', 'H1BVR'): 89, ('T', 'L6R'): 81, ('T', 'Q6V7'): 66, ('T', 'H1BVR'): 100, ('O', 'C3PM'): 115, ('I3R', 'YMOJ'): 102, ('I3R', 'S6IY'): 110, ('S6IY', 'IV'): 82, ('IV', 'VEQ'): 162}],
        [NTG06,['H1BVR', 'KK', 'J4', 'Q6V7', 'JT', 'GR8BU', 'VBS0I', 'L', 'J2VL', 'P', 'O0', 'IV', 'I', 'VEQ', 'G', 'T', 'VYXB2', 'ORL', 'G22P', 'XTTQ', 'C3PM', 'L6R', 'AXDC7', 'M2N', 'MYRVD', 'QS', 'VQ', 'JY2', 'TR', 'M'],2376,{('H1BVR', 'T'): 100, ('H1BVR', 'VYXB2'): 56, ('KK', 'G'): 115, ('KK', 'JY2'): 54, ('J4', 'GR8BU'): 63, ('J4', 'IV'): 69, ('J4', 'VEQ'): 93, ('Q6V7', 'T'): 66, ('JT', 'L6R'): 57, ('JT', 'M'): 61, ('JT', 'GR8BU'): 107, ('GR8BU', 'C3PM'): 111, ('VBS0I', 'O0'): 55, ('VBS0I', 'G'): 58, ('L', 'AXDC7'): 62, ('J2VL', 'L6R'): 59, ('P', 'I'): 78, ('O0', 'L6R'): 68, ('I', 'G'): 78, ('T', 'L6R'): 81, ('T', 'XTTQ'): 126, ('VYXB2', 'QS'): 73, ('VYXB2', 'G22P'): 77, ('VYXB2', 'MYRVD'): 110, ('ORL', 'MYRVD'): 118, ('XTTQ', 'VQ'): 139, ('AXDC7', 'TR'): 82, ('M2N', 'QS'): 86, ('MYRVD', 'TR'): 74}],
        [NTG06,['M2N', 'D2L', 'JY2', 'KK', 'ORL', 'Q6V7', 'JT', 'VYXB2', 'QS', 'CLHH', 'Y', 'G22P', 'SGN7L', 'IV', 'N', 'S6IY', 'WD', 'S', 'AXDC7', 'EKQI', 'KD', 'C3PM', 'L', 'YMOJ', 'I', 'VBS0I', 'XTTQ', 'MC', 'SYQ', 'T', 'I3R', 'G', 'QP0'],2453,{('M2N', 'QS'): 86, ('D2L', 'VYXB2'): 57, ('D2L', 'KK'): 95, ('JY2', 'KK'): 54, ('JY2', 'SGN7L'): 82, ('ORL', 'EKQI'): 59, ('Q6V7', 'WD'): 84, ('Q6V7', 'T'): 66, ('JT', 'S'): 55, ('JT', 'EKQI'): 60, ('VYXB2', 'G22P'): 77, ('VYXB2', 'QS'): 73, ('QS', 'Y'): 97, ('CLHH', 'I'): 65, ('CLHH', 'G22P'): 62, ('CLHH', 'XTTQ'): 85, ('Y', 'MC'): 88, ('SGN7L', 'KD'): 86, ('IV', 'S6IY'): 82, ('N', 'VBS0I'): 116, ('S6IY', 'MC'): 84, ('WD', 'QP0'): 112, ('AXDC7', 'L'): 62, ('EKQI', 'QP0'): 70, ('C3PM', 'T'): 117, ('L', 'YMOJ'): 72, ('YMOJ', 'SYQ'): 71, ('I', 'I3R'): 64, ('I', 'G'): 78, ('VBS0I', 'G'): 58, ('MC', 'SYQ'): 77, ('I3R', 'QP0'): 59}],
        [NTG06,['IV', 'ORL', 'VEQ', 'VBS0I', 'G', 'L6R', 'VYXB2', 'J4', 'P', 'S6IY', 'D2L', 'YMOJ', 'ETH', 'MYRVD', 'TR', 'JT', 'MC', 'L', 'T', 'G22P', 'VQ', 'QP0', 'AXDC7', 'QS', 'ATAO', 'O0', 'C3PM'],2170,{('IV', 'S6IY'): 82, ('IV', 'J4'): 69, ('ORL', 'MYRVD'): 118, ('VEQ', 'J4'): 93, ('VBS0I', 'O0'): 55, ('VBS0I', 'G'): 58, ('L6R', 'JT'): 57, ('L6R', 'O0'): 68, ('L6R', 'T'): 81, ('VYXB2', 'D2L'): 57, ('VYXB2', 'ATAO'): 70, ('VYXB2', 'QS'): 73, ('VYXB2', 'G22P'): 77, ('VYXB2', 'MYRVD'): 110, ('J4', 'QP0'): 88, ('P', 'D2L'): 112, ('P', 'MC'): 106, ('S6IY', 'MC'): 84, ('S6IY', 'ETH'): 97, ('D2L', 'JT'): 108, ('YMOJ', 'L'): 72, ('MYRVD', 'TR'): 74, ('TR', 'AXDC7'): 82, ('L', 'AXDC7'): 62, ('T', 'C3PM'): 117, ('VQ', 'ATAO'): 100}],
        [NTG07,['FAD', 'N5SX', 'M7', 'HRV', 'EHAMP', 'N3O7', 'OD1WT', 'ZR', 'JV4S4', 'KJL', 'PFWA8', 'I0NSL', 'TISM', 'RQ1CX', 'X', 'DD11', 'JV6SJ', 'OT5KT', 'UT', 'P64', 'T6RYT', 'R3A', 'OQ', 'G', 'O14', 'VY22V', 'I2', 'U7', 'W', 'EKSL', 'J', 'PGZ', 'KYI', 'K', 'XKF', 'DWQYV', 'TFO6', 'Z', 'T3T', 'IHCOE', 'B4K3I', 'CH', 'WBQ', 'GI6A', 'MRNQ', 'N8SO', 'L', 'HWU4F', 'A', 'IZ5S', 'DZ', 'TO1S0', 'C621', 'N5RT4', 'W1', 'U', 'Z3OE9', 'C53', 'ZAK5', 'N73', 'PX5', 'B', 'B1CX', 'WG', 'MVZ1', 'HFOE', 'EBG', 'L5', 'HZ', 'DQ', 'D82RD', 'SH6K', 'GK', 'FDL', 'W0V', 'VZ1V1', 'B24F'],5219,{('FAD', 'O14'): 51, ('N5SX', 'HWU4F'): 64, ('M7', 'WBQ'): 76, ('HRV', 'HZ'): 53, ('EHAMP', 'K'): 69, ('N3O7', 'HWU4F'): 55, ('N3O7', 'GK'): 56, ('N3O7', 'WG'): 60, ('OD1WT', 'I0NSL'): 70, ('ZR', 'C621'): 76, ('JV4S4', 'Z3OE9'): 69, ('JV4S4', 'O14'): 53, ('JV4S4', 'B24F'): 63, ('KJL', 'B1CX'): 86, ('PFWA8', 'HZ'): 50, ('I0NSL', 'GI6A'): 58, ('TISM', 'OQ'): 77, ('RQ1CX', 'C621'): 81, ('RQ1CX', 'DD11'): 52, ('RQ1CX', 'DQ'): 55, ('RQ1CX', 'K'): 60, ('RQ1CX', 'I2'): 64, ('RQ1CX', 'N73'): 65, ('RQ1CX', 'HZ'): 81, ('RQ1CX', 'VZ1V1'): 81, ('X', 'DWQYV'): 83, ('X', 'B4K3I'): 85, ('X', 'TO1S0'): 108, ('JV6SJ', 'O14'): 74, ('OT5KT', 'ZAK5'): 72, ('UT', 'T3T'): 65, ('UT', 'U'): 68, ('P64', 'C621'): 53, ('P64', 'MRNQ'): 70, ('T6RYT', 'SH6K'): 85, ('R3A', 'U'): 101, ('OQ', 'GK'): 81, ('G', 'D82RD'): 63, ('O14', 'TFO6'): 65, ('VY22V', 'K'): 76, ('VY22V', 'ZAK5'): 62, ('VY22V', 'PX5'): 62, ('VY22V', 'N5RT4'): 67, ('I2', 'DZ'): 56, ('I2', 'IZ5S'): 60, ('I2', 'FDL'): 89, ('U7', 'B4K3I'): 86, ('W', 'N5RT4'): 64, ('EKSL', 'HZ'): 65, ('J', 'GI6A'): 56, ('J', 'L'): 65, ('J', 'N8SO'): 84, ('PGZ', 'PX5'): 50, ('KYI', 'L'): 52, ('XKF', 'L5'): 68, ('XKF', 'C53'): 63, ('DWQYV', 'IZ5S'): 67, ('TFO6', 'D82RD'): 60, ('Z', 'MRNQ'): 54, ('T3T', 'DZ'): 62, ('T3T', 'Z3OE9'): 63, ('IHCOE', 'N5RT4'): 100, ('CH', 'U'): 91, ('WBQ', 'ZAK5'): 64, ('GI6A', 'D82RD'): 66, ('HWU4F', 'U'): 60, ('HWU4F', 'SH6K'): 97, ('A', 'L5'): 51, ('A', 'W0V'): 83, ('IZ5S', 'MVZ1'): 68, ('DZ', 'L5'): 65, ('W1', 'WG'): 73, ('ZAK5', 'HFOE'): 53, ('B', 'MVZ1'): 59, ('B1CX', 'EBG'): 87, ('EBG', 'B24F'): 73}],
        [NTG07,['W0V', 'O7', 'U7', 'VZ1V1', 'IZ5S', 'X', 'M7', 'DZ', 'D', 'GK', 'OT5KT', 'N3O7', 'XKF', 'HUK', 'EH', 'AGQO', 'KJL', 'B1CX', 'R3A', 'DQ', 'CH', 'OD1WT', 'N8SO', 'N73', 'Z3OE9', 'W', 'UT', 'B24F', 'IHCOE', 'B4K3I', 'WBQ', 'FAD', 'N', 'A4EY', 'I2', 'MRNQ', 'T3T', 'A', 'TFO6', 'R85', 'O14', 'TISM', 'J', 'WG', 'MVZ1', 'G', 'N3LS', 'KT2C', 'KYI', 'N5RT4', 'PFWA8', 'D82RD', 'U', 'D5XQ', 'PX5', 'ZAK5', 'PGZ', 'DD11', 'C', 'T8A', 'JV6SJ', 'R6S', 'OQ', 'C621', 'I0NSL', 'JV4S4', 'PWM'],4790,{('W0V', 'A'): 83, ('O7', 'VZ1V1'): 75, ('U7', 'B4K3I'): 86, ('VZ1V1', 'D'): 77, ('IZ5S', 'I2'): 60, ('IZ5S', 'MVZ1'): 68, ('X', 'O14'): 88, ('X', 'B4K3I'): 85, ('M7', 'WBQ'): 76, ('DZ', 'T3T'): 62, ('DZ', 'I2'): 56, ('DZ', 'HUK'): 62, ('D', 'Z3OE9'): 74, ('D', 'A'): 73, ('GK', 'D82RD'): 72, ('GK', 'N3O7'): 56, ('GK', 'J'): 88, ('OT5KT', 'ZAK5'): 72, ('N3O7', 'WG'): 60, ('XKF', 'Z3OE9'): 70, ('EH', 'ZAK5'): 66, ('AGQO', 'G'): 68, ('KJL', 'B1CX'): 86, ('B1CX', 'N3LS'): 68, ('B1CX', 'MRNQ'): 88, ('R3A', 'U'): 101, ('DQ', 'D82RD'): 77, ('DQ', 'D5XQ'): 75, ('CH', 'C'): 62, ('OD1WT', 'I0NSL'): 70, ('N8SO', 'J'): 84, ('N8SO', 'R6S'): 98, ('N73', 'C'): 64, ('Z3OE9', 'T3T'): 63, ('Z3OE9', 'JV4S4'): 69, ('W', 'ZAK5'): 67, ('W', 'N5RT4'): 64, ('UT', 'C'): 73, ('UT', 'T3T'): 65, ('UT', 'U'): 68, ('B24F', 'JV4S4'): 63, ('IHCOE', 'N5RT4'): 100, ('WBQ', 'PGZ'): 91, ('WBQ', 'C'): 60, ('WBQ', 'ZAK5'): 64, ('FAD', 'O14'): 51, ('N', 'C'): 56, ('A4EY', 'C621'): 75, ('T3T', 'T8A'): 75, ('TFO6', 'O14'): 65, ('TFO6', 'D82RD'): 60, ('R85', 'PFWA8'): 62, ('O14', 'JV4S4'): 53, ('O14', 'JV6SJ'): 74, ('TISM', 'T8A'): 50, ('TISM', 'OQ'): 77, ('TISM', 'N3LS'): 89, ('J', 'KYI'): 67, ('G', 'D82RD'): 63, ('N3LS', 'I0NSL'): 81, ('KT2C', 'D82RD'): 59, ('PFWA8', 'JV4S4'): 94, ('U', 'PWM'): 114, ('PX5', 'PGZ'): 50, ('PGZ', 'DD11'): 90, ('DD11', 'C621'): 88}],
        [NTG07,['FDL', 'EH', 'N5RT4', 'C', 'G', 'WBQ', 'VY22V', 'TO1S0', 'N73', 'W2', 'ZR', 'UT', 'N', 'SH6K', 'PFWA8', 'TFO6', 'DD11', 'CH', 'ZAK5', 'B24F', 'D', 'DZ', 'Z3OE9', 'B4K3I', 'L5', 'T3T', 'D5XQ', 'K', 'DQ', 'KT2C', 'L', 'RQ1CX', 'W1', 'HZ', 'OQ', 'B', 'EBG', 'KYI', 'TISM', 'OD1WT', 'C53', 'MRNQ', 'MVZ1', 'O7', 'IHCOE', 'PGZ', 'HFOE', 'FAD', 'N3O7', 'W', 'EKSL', 'N8SO', 'KJL', 'W0V', 'J', 'U', 'C621', 'OT5KT', 'AGQO', 'N3LS', 'Z', 'HUK', 'EHAMP', 'VZ1V1', 'WG', 'GK', 'DWQYV', 'JV4S4', 'O14', 'X', 'P64', 'E', 'A', 'R85', 'I0NSL', 'HWU4F', 'GI6A', 'U7', 'T6RYT', 'XKF', 'R6S', 'T8A', 'R3A', 'B1CX', 'N5SX', 'PWM', 'IZ5S', 'D82RD', 'I2', 'A4EY', 'M7', 'JV6SJ'],6073,{('FDL', 'D'): 58, ('EH', 'ZAK5'): 66, ('EH', 'E'): 77, ('N5RT4', 'W'): 64, ('N5RT4', 'IHCOE'): 100, ('C', 'N'): 56, ('C', 'B'): 54, ('C', 'WBQ'): 60, ('C', 'CH'): 62, ('C', 'N73'): 64, ('G', 'D82RD'): 63, ('G', 'AGQO'): 68, ('WBQ', 'ZAK5'): 64, ('WBQ', 'M7'): 76, ('VY22V', 'ZAK5'): 62, ('VY22V', 'PGZ'): 79, ('TO1S0', 'O7'): 103, ('W2', 'DZ'): 93, ('ZR', 'D'): 67, ('ZR', 'PWM'): 75, ('UT', 'T3T'): 65, ('N', 'RQ1CX'): 60, ('SH6K', 'T6RYT'): 85, ('PFWA8', 'R85'): 62, ('PFWA8', 'HZ'): 50, ('TFO6', 'D82RD'): 60, ('TFO6', 'O14'): 65, ('DD11', 'RQ1CX'): 52, ('ZAK5', 'HFOE'): 53, ('ZAK5', 'W'): 67, ('ZAK5', 'OT5KT'): 72, ('B24F', 'JV4S4'): 63, ('D', 'DWQYV'): 60, ('D', 'C53'): 66, ('D', 'EBG'): 67, ('D', 'VZ1V1'): 77, ('DZ', 'I2'): 56, ('DZ', 'T3T'): 62, ('DZ', 'HUK'): 62, ('DZ', 'L5'): 65, ('Z3OE9', 'T3T'): 63, ('B4K3I', 'X'): 85, ('B4K3I', 'U7'): 86, ('L5', 'A'): 51, ('D5XQ', 'DQ'): 75, ('K', 'RQ1CX'): 60, ('K', 'R85'): 50, ('K', 'EHAMP'): 69, ('DQ', 'RQ1CX'): 55, ('KT2C', 'RQ1CX'): 58, ('KT2C', 'N5SX'): 52, ('KT2C', 'D82RD'): 59, ('L', 'J'): 65, ('L', 'KYI'): 52, ('RQ1CX', 'I2'): 64, ('W1', 'WG'): 73, ('HZ', 'EKSL'): 65, ('OQ', 'TISM'): 77, ('B', 'MVZ1'): 59, ('TISM', 'T8A'): 50, ('OD1WT', 'I0NSL'): 70, ('C53', 'XKF'): 63, ('MRNQ', 'P64'): 70, ('MRNQ', 'Z'): 54, ('O7', 'VZ1V1'): 75, ('HFOE', 'T8A'): 69, ('FAD', 'O14'): 51, ('N3O7', 'HWU4F'): 55, ('N3O7', 'GK'): 56, ('N3O7', 'WG'): 60, ('N8SO', 'J'): 84, ('KJL', 'B1CX'): 86, ('W0V', 'A'): 83, ('J', 'GI6A'): 56, ('U', 'HWU4F'): 60, ('U', 'R3A'): 101, ('C621', 'P64'): 53, ('C621', 'A4EY'): 75, ('N3LS', 'I0NSL'): 81, ('N3LS', 'B1CX'): 68, ('DWQYV', 'R6S'): 65, ('DWQYV', 'IZ5S'): 67, ('DWQYV', 'X'): 83, ('JV4S4', 'O14'): 53, ('O14', 'JV6SJ'): 74, ('P64', 'R6S'): 68, ('I0NSL', 'GI6A'): 58, ('HWU4F', 'N5SX'): 64, ('GI6A', 'D82RD'): 66, ('T6RYT', 'R6S'): 97, ('IZ5S', 'I2'): 60}],
        ])
    def test_base(self,ntg,p_list, e_weight, e_edges_weights):
        var_name = get_var_name(ntg)
        weight, tree = underground_estimate(ntg,p_list)
        self.assertEqual(weight, e_weight,f"Grafo: {var_name} para {p_list} weight")       
        self.assertCountEqual(tree.nodes,p_list,f"Grafo: {var_name} para {p_list} tree nodes")
        self.assertTrue(nx.is_tree(tree),f"Grafo: {var_name} para {p_list} is_tree")
        self.assertTrue(sum(nx.get_edge_attributes(tree,'Distance').values())==e_weight,f"Grafo: {var_name} para {p_list} edge weights")
    
    def test_None(self):
        self.assertIsNone(underground_estimate(None,['A']))
        self.assertIsNone(underground_estimate(NTG01,None))
    
    def test_null(self):
        self.assertIsNone(underground_estimate(nx.DiGraph(),['A']))
        self.assertIsNone(underground_estimate(NTG01,[]))

    def test_Invalid(self):
        self.assertIsNone(underground_estimate(NTG01,['A','W']))

if __name__ == '__main__':
    unittest.main(verbosity=2)