class Node:
    def __init__(self, key: int, value: int):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity

        self.head = Node(None, None)
        self.tail = Node(None, None)

        self.head.next = self.tail
        self.tail.prev = self.head

    def remove_node(self, node: Node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def insert_node(self, node: Node):
        node.next = self.tail
        node.prev = self.tail.prev
        self.tail.prev.next = node
        self.tail.prev = node

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        node = self.cache[key]

        self.remove_node(node)
        self.insert_node(node)

        return node.value

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.value = value

            self.remove_node(node)
            self.insert_node(node)
            return

        node = Node(key, value)
        self.cache[key] = node
        self.insert_node(node)

        if len(self.cache) > self.capacity:
            old_node = self.head.next
            self.remove_node(old_node)
            del self.cache[old_node.key]