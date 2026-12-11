
from enum import Enum, auto


class TokenType(Enum):
    NUMBER = auto()
    IDENT = auto()
    LET = auto()
    PLUS = auto()
    MINUS = auto()
    EQ = auto()
    SEMICOLON = auto()
    EOF = auto()
    PRINT = auto()
    MULTIPLY = auto()
    DIVIDE = auto()

class Token:
    def __init__(self, token_type, lexeme):
        self.type = token_type
        self.lexeme = lexeme

    def __repr__(self):
        return f"<{self.type.name}>{self.lexeme}</{self.type.name}>"


class Scanner:
    keywords = {
        "let": TokenType.LET,
        "print": TokenType.PRINT
    }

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

    def skip_whitespace(self):
        while self.peek() in [' ', '\r', '\t', '\n']:
            self.advance()

    def is_alpha(self, char):
        return char.isalpha() or char == '_'

    def is_alphanumeric(self, char):
        return self.is_alpha(char) or char.isdigit()

    def number(self):
        start = self.current

        while self.peek().isdigit():
            self.advance()

        lexeme = self.input[start:self.current]
        return Token(TokenType.NUMBER, lexeme)

    def identifier(self):
        start = self.current

        while self.is_alphanumeric(self.peek()):
            self.advance()

        lexeme = self.input[start:self.current]
        token_type = self.keywords.get(lexeme, TokenType.IDENT)

        return Token(token_type, lexeme)

    def next_token(self):
        self.skip_whitespace()
        char = self.peek()

        if char.isdigit():
            return self.number()

        if self.is_alpha(char):
            return self.identifier()

        if char == '+':
            self.advance()
            return Token(TokenType.PLUS, '+')

        if char == '-':
            self.advance()
            return Token(TokenType.MINUS, '-')

        if char == '*':
            self.advance()
            return Token(TokenType.MULTIPLY, '*')

        if char == '/':
            self.advance()
            return Token(TokenType.DIVIDE, '/')

        if char == '=':
            self.advance()
            return Token(TokenType.EQ, '=')

        if char == ';':
            self.advance()
            return Token(TokenType.SEMICOLON, ';')

        if char == '\0':
            return Token(TokenType.EOF, 'EOF')

        raise SyntaxError(
            f"Erro léxico: caractere inesperado '{char}'"
        )
