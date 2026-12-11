
class Interpreter:
    def __init__(self):
        self.stack = []
        self.variables = {}

    def execute(self, commands):
        for command in commands:
            parts = command.split()
            operation = parts[0]

            if operation == "push":
                argument = parts[1]

                if argument in self.variables:
                    value = self.variables[argument]
                else:
                    value = int(argument)

                self.stack.append(value)

            elif operation == "pop":
                variable = parts[1]

                if not self.stack:
                    raise RuntimeError("Pilha vazia")

                self.variables[variable] = self.stack.pop()

            elif operation == "add":
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(a + b)

            elif operation == "sub":
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(a - b)


            elif operation == "mul":
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(a * b)

            elif operation == "div":
                b = self.stack.pop()
                a = self.stack.pop()
                if b == 0:
                
                    raise RuntimeError("Divisão por zero")
                self.stack.append(a / b)

            elif operation == "print":
                if not self.stack:
                    raise RuntimeError("Pilha vazia")

                print(self.stack.pop())

            else:
                raise RuntimeError(
                    f"Comando desconhecido: {operation}"
                )
