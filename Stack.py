class Node:
    """Standard Node for a Singly Linked List."""
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        # The 'top' acts as the head of our linked list
        self.top = None

    def push(self, data):
        """O(1) - Inserts a new element at the top."""
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        print(f"Pushed: {data}")

    def pop(self):
        """O(1) - Removes and returns the top element."""
        if self.top is None:
            return "Error: Stack is empty"

        popped_node = self.top
        self.top = self.top.next
        return popped_node.data

    def peek(self):
        """O(1) - Returns the top element without removing it."""
        if self.top is None:
            return "Error: Stack is empty"
        return self.top.data

    def is_empty(self):
        """Checks if the stack has no elements."""
        return self.top is None


# --- TESTING THE CODE ---
if __name__ == "__main__":
    my_stack = Stack()

    my_stack.push(10)
    my_stack.push(20)
    my_stack.push(30)

    print(f"Peek at top: {my_stack.peek()}")
    print(f"Popped: {my_stack.pop()}")
    print(f"Popped: {my_stack.pop()}")
    print(f"Is it empty? {my_stack.is_empty()}")
    print(f"Popped: {my_stack.pop()}")
    print(f"Popped: {my_stack.pop()}")