
from scanner import Scanner, TokenType


class Parser:
    def __init__(self, input_text):
        self.scanner = Scanner(input_text)
        self.current_token = self.scanner.next_token()

    def next_token(self):
        self.current_token = self.scanner.next_token()

    def match(self, expected_type):
        if self.current_token.type == expected_type:
            token = self.current_token
            self.next_token()
            return token
        else:
            raise SyntaxError(
                f"Erro de sintaxe: esperado {expected_type.name}"
            )

    def parse(self):
        while self.current_token.type != TokenType.EOF:
            self.statement()

    def statement(self):
        self.match(TokenType.LET)

        variable = self.match(TokenType.IDENT)

        self.match(TokenType.EQ)

        self.expr()

        self.match(TokenType.SEMICOLON)

        print("pop " + variable.lexeme)

    def expr(self):
        self.number()
        self.oper()

    def number(self):
        if self.current_token.type == TokenType.NUMBER:
            print("push " + self.current_token.lexeme)
            self.match(TokenType.NUMBER)
        else:
            raise SyntaxError("Era esperado um número")

    def oper(self):
        if self.current_token.type == TokenType.PLUS:
            self.match(TokenType.PLUS)
            self.number()
            print("add")
            self.oper()

        elif self.current_token.type == TokenType.MINUS:
            self.match(TokenType.MINUS)
            self.number()
            print("sub")
            self.oper()
