
from scanner import Scanner


class Parser:
    def __init__(self, input_text):
        self.scanner = Scanner(input_text)
        self.current_token = self.scanner.next_token()

    def next_token(self):
        self.current_token = self.scanner.next_token()

    def match(self, expected):
        if self.current_token == expected:
            self.next_token()
        else:
            raise SyntaxError("Erro de sintaxe")

    def parse(self):
        self.expr()

        if self.current_token != '\0':
            raise SyntaxError("Expressão inválida")

    def expr(self):
        self.digit()
        self.oper()

    def digit(self):
        if self.current_token.isdigit():
            print("push " + self.current_token)
            self.match(self.current_token)
        else:
            raise SyntaxError("Era esperado um número")

    def oper(self):
        if self.current_token == '+':
            self.match('+')
            self.digit()
            print("add")
            self.oper()

        elif self.current_token == '-':
            self.match('-')
            self.digit()
            print("sub")
            self.oper()
