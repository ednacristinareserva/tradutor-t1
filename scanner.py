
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

    def next_token(self):
        char = self.peek()

        if char.isdigit():
            self.advance()
            return char

        if char in ['+', '-']:
            self.advance()
            return char

        return '\0'
