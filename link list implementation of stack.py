class Node:
    def __init__ (this,value):
        this.value = value
        this.next = None

class Stack:
    def __init__(this):
        this.top = None

    def is_empty(this):
        return this.top is None

    def push(this,value):
        new_node = Node(value)
        new_node.next = this.top
        this.top = new_node

    def pop(this):
        if this.is_empty():
            return None
        popped_value = this.top.value
        this.top = this.top.next
        return popped_value

    def peek(this):
        if this.is_empty():
            return None
        return this.top.value


stack = Stack()
stack.push(1)
stack.push(2)
stack.push(3)
stack.push(4)
stack.push(5)


print ("peek :",stack.peek())

stack.pop()
print ("pop :",stack.pop())
print ("peek :",stack.peek())

