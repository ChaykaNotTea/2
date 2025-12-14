class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None
    def push(self,item):
        new_node = Node(item)
        new_node.next = self.top
        self.top = new_node
    def pop(self):
        if self.is_empty():
            raise Exception("Пуст")
        data = self.top.data
        self.top = self.top.next
        return data
    def peek(self):
        if self.is_empty():
            raise Exception("Пуст")
        return self.top.data

    def is_empty(self):
        return self.top is None

    def __str__(self):
        items = []
        current = self.top
        while current:
            items.append(str(current.data))
            current = current.next
        return " -> ".join(reversed(items)) if items else "Пустой стек"


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None
    def enqueue(self,item):
        new_node = Node(item)
        if self.is_empty():
            self.front=self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node
    def dequeue(self):
        if self.is_empty():
            raise Exception("Пуст")
        data = self.front.data
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        return data
    def is_empty(self):
        return self.front is None

    def __str__(self):
        items = []
        current = self.front
        while current:
            items.append(str(current.data))
            current = current.next
        return " -> ".join(reversed(items)) if items else "Пусто"


if __name__ == "__main__":
    print("=== Тестирование Stack ===")
    stack = Stack()
    print(f"Стек пуст? {stack.is_empty()}")

    stack.push(10)
    stack.push(20)
    stack.push(30)
    print(f"Стек: {stack}")

    print(f"Вершина: {stack.peek()}")
    print(f"Удалёно: {stack.pop()}")