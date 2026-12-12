
class Interpreter:
    def __init__(self):
        self.stack = []
        self.variables = {}

    def pop_two_values(self):
        if len(self.stack) < 2:
            raise RuntimeError("Pilha sem valores suficientes")

        b = self.stack.pop()
        a = self.stack.pop()
        return a, b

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
                a, b = self.pop_two_values()
                self.stack.append(a + b)

            elif operation == "sub":
                a, b = self.pop_two_values()
                self.stack.append(a - b)

            elif operation == "mul":
                a, b = self.pop_two_values()
                self.stack.append(a * b)

            elif operation == "div":
                a, b = self.pop_two_values()

                if b == 0:
                    raise ZeroDivisionError("Divisão por zero")

                self.stack.append(a / b)

            elif operation == "print":
                if not self.stack:
                    raise RuntimeError("Pilha vazia")

                print(self.stack.pop())

            else:
                raise RuntimeError(
                    f"Comando desconhecido: {operation}"
                )
