from parser import Parser

expressao = "let a = 42 + 5;"

parser = Parser(expressao)
parser.parse()