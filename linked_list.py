
class Node:
    """
    A Node class to store integer data and a reference to the next node.
    """

    def __init__(self, data):
        """Create a node containing data and no successor."""
        self.data = data
        self.next = None


class LinkedList:
    """
    A singly linked list that holds Node objects and performs operations using recursion.
    """

    def __init__(self):
        """Create an empty linked list."""
        self.head = None

    def insert_at_front(self, data):
        """Insert data at the head of the list in O(1) time."""
        node = Node(data)
        node.next = self.head
        self.head = node

    def insert_at_end(self, data):
        """Append data after traversing to the end of the list."""
        node = Node(data)
        if self.head is None:
            self.head = node
            return

        current = self.head
        while current.next is not None:
            current = current.next
        current.next = node

    def recursive_sum(self):
        """Sum node data recursively, using zero as the empty-list base case."""
        def sum_from(node):
            if node is None:
                return 0
            return node.data + sum_from(node.next)

        return sum_from(self.head)

    def recursive_reverse(self):
        """Reverse links in place; recursion ends when no current node remains."""
        def reverse_from(previous, current):
            if current is None:
                # The previous node is the new head once no nodes remain.
                return previous

            next_node = current.next
            current.next = previous
            return reverse_from(current, next_node)

        self.head = reverse_from(None, self.head)

    def recursive_search(self, target):
        """Search recursively; stop with False at None or True when data matches."""
        def search_from(node):
            if node is None:
                return False
            if node.data == target:
                return True
            return search_from(node.next)

        return search_from(self.head)

    def display(self):
        """Print the list from head to tail, including its terminating None."""
        values = []
        current = self.head
        while current is not None:
            values.append(str(current.data))
            current = current.next
        print(" -> ".join(values + ["None"]))
