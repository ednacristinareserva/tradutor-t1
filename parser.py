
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
        if self.current_token.type == TokenType.LET:
            self.match(TokenType.LET)
            variable = self.match(TokenType.IDENT)
            self.match(TokenType.EQ)

            self.expr()

            self.match(TokenType.SEMICOLON)
            print("pop " + variable.lexeme)

        elif self.current_token.type == TokenType.PRINT:
            self.match(TokenType.PRINT)

            self.expr()

            self.match(TokenType.SEMICOLON)
            print("print")

        else:
            raise SyntaxError("Instrução inválida")

    def expr(self):
        self.operand()
        self.oper()

    def operand(self):
        if self.current_token.type == TokenType.NUMBER:
            print("push " + self.current_token.lexeme)
            self.match(TokenType.NUMBER)

        elif self.current_token.type == TokenType.IDENT:
            print("push " + self.current_token.lexeme)
            self.match(TokenType.IDENT)

        else:
            raise SyntaxError("Era esperado um número ou identificador")

    def oper(self):
        if self.current_token.type == TokenType.PLUS:
            self.match(TokenType.PLUS)
            self.operand()
            print("add")
            self.oper()

        elif self.current_token.type == TokenType.MINUS:
            self.match(TokenType.MINUS)
            self.operand()
            print("sub")
            self.oper()
