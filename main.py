
from parser import Parser
from interpreter import Interpreter

programa = """
let a = 42 + 5;
print a + 6;
"""

parser = Parser(programa)
comandos = parser.parse()

print("Comandos gerados:")
for comando in comandos:
    print(comando)

print("\nResultado da execução:")

interpreter = Interpreter()
interpreter.execute(comandos)
