class twoStack:
    def __init__(self):
        self.stack_input = []
        self.stack_output = []
    def enqueue(self,item):
        self.stack_input.append(item)

    def dequeue(self):
        if self.is_empty:
            return None
        if self.stack_output:
            while self.stack_input:
                self.stack_output.append(self.stack_input.pop())
        item = self.stack_output.pop()
        return item

    def peek(self):
        if self.is_empty():
            return None
        if not self.stack_output:
            while self.stack_input:
                self.stack_output.append(self.stack_input.pop())
        return self.stack_output[-1]

    def is_empty(self):
        return not self .stack_output and not self.stack_input
