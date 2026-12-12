class Stack:
    def __init__(self):
        self.stack = []

    def is_empty(self):
        return len(self.stack) == 0

    def push(self,item):
        self.stack.append(item)
        return item

    def pop(self):
        return self.stack.pop()

    def peek(self):
        return self.stack[-1]


def is_bracket(b):
    return b in ['(', '[', '{', ')', ']', '}']  
def is_balanced(code):
    openning = ['(', '[', '{']
    closing  = [')', ']', '}']
    s = Stack()
    for b in code:
        if is_bracket(b):
            if b in closing:
                if s.is_empty():
                    return False
                elif closing.index(b) != openning.index(s.peek()):
                    return False       
                s.pop()     
            elif b in openning:
                s.push(b)
    if not s.is_empty():
        return False
    return True
