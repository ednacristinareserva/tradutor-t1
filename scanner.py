
from enum import Enum, auto


class TokenType(Enum):
    NUMBER = auto()
    PLUS = auto()
    MINUS = auto()
    EOF = auto()


class Token:
    def __init__(self, token_type, lexeme):
        self.type = token_type
        self.lexeme = lexeme

    def __repr__(self):
        return f"<{self.type.name}>{self.lexeme}</{self.type.name}>"


class Scanner:
    def __init__(self, input_text):
        self.input = input_text
        self.current = 0

    def peek(self):
        if self.current < len(self.input):
            return self.input[self.current]
        return '\0'

    def advance(self):
        char = self.peek()

        if char != '\0':
            self.current += 1

        return char

    def number(self):
        start = self.current

        while self.peek().isdigit():
            self.advance()

        lexeme = self.input[start:self.current]
        return Token(TokenType.NUMBER, lexeme)


    def skip_whitespace(self):
        while self.peek() in [' ', '\r', '\t', '\n']:
            self.advance()
    

    def next_token(self):
        self.skip_whitespace()
        char = self.peek()

        if char.isdigit():
            return self.number()

        if char == '+':
            self.advance()
            return Token(TokenType.PLUS, '+')

        if char == '-':
            self.advance()
            return Token(TokenType.MINUS, '-')

        if char == '\0':
            return Token(TokenType.EOF, 'EOF')

        raise SyntaxError(f"Erro léxico: caractere inesperado '{char}'")
