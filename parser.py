
class Parser:
    def __init__(self, input_text):
        self.input = input_text
        self.current = 0

    def peek(self):
        if self.current < len(self.input):
            return self.input[self.current]
        return '\0'

    def match(self, char):
        if char == self.peek():
            self.current += 1
        else:
            raise SyntaxError("Erro de sintaxe")

    def parse(self):
        self.expr()

        if self.peek() != '\0':
            raise SyntaxError("Expressão inválida")

    def expr(self):
        self.digit()
        self.oper()

    def digit(self):
        char = self.peek()

        if char.isdigit():
            print("push " + char)
            self.match(char)
        else:
            raise SyntaxError("Era esperado um número")

    def oper(self):
        if self.peek() == '+':
            self.match('+')
            self.digit()
            print("add")
            self.oper()

        elif self.peek() == '-':
            self.match('-')
            self.digit()
            print("sub")
            self.oper()
