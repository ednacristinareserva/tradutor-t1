
from parser import Parser

programa = """
let a = 42 + 5;
print a + 6;
"""

parser = Parser(programa)
comandos = parser.parse()

for comando in comandos:
    print(comando)
