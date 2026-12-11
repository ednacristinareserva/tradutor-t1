from parser import Parser

expressao = """
let a = 42 + 5;
print a + 6;
"""

parser = Parser(expressao)
parser.parse()