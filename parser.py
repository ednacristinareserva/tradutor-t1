
from scanner import Scanner, TokenType


class Parser:
    def __init__(self, input_text):
        self.scanner = Scanner(input_text)
        self.current_token = self.scanner.next_token()
        self.commands = []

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

        return self.commands

    def statement(self):
        if self.current_token.type == TokenType.LET:
            self.let_statement()

        elif self.current_token.type == TokenType.PRINT:
            self.print_statement()

        else:
            raise SyntaxError("Instrução inválida")

    def let_statement(self):
        self.match(TokenType.LET)
        variable = self.match(TokenType.IDENT)
        self.match(TokenType.EQ)

        self.expr()

        self.commands.append("pop " + variable.lexeme)

        self.match(TokenType.SEMICOLON)

    def print_statement(self):
        self.match(TokenType.PRINT)

        self.expr()

        self.commands.append("print")

        self.match(TokenType.SEMICOLON)

    def expr(self):
        self.term()

        while self.current_token.type in (
            TokenType.PLUS,
            TokenType.MINUS
        ):
            operator = self.current_token.type
            self.match(operator)
            self.term()

            if operator == TokenType.PLUS:
                self.commands.append("add")
            else:
                self.commands.append("sub")

    def term(self):
        self.operand()

        while self.current_token.type in (
            TokenType.MULTIPLY,
            TokenType.DIVIDE
        ):
            operator = self.current_token.type
            self.match(operator)
            self.operand()

            if operator == TokenType.MULTIPLY:
                self.commands.append("mul")
            else:
                self.commands.append("div")

    def operand(self):
        if self.current_token.type == TokenType.NUMBER:
            self.commands.append("push " + self.current_token.lexeme)
            self.match(TokenType.NUMBER)

        elif self.current_token.type == TokenType.IDENT:
            self.commands.append("push " + self.current_token.lexeme)
            self.match(TokenType.IDENT)

        else:
            raise SyntaxError(
                "Era esperado um número ou identificador"
            )
