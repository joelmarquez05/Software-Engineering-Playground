from collections import OrderedDict

# hash map: {key (int) -> node1}
# double linked list: HEAD <=> (3) <=> (4) <=> (5) <=> 10 <=> TAIL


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

# NEW.next = TAIL
# NEW.prev = TAIL.prev
# TAIL.prev.next = NEW
# TAIL.prev = NEW

# old.prev.next = old.next
# old.next.prev = old.prev

    def get(self, key: int) -> int:
        if key in self.cache:
            value = self.cache[key].value

            # Remove the previous instance
            old_node = self.cache[key]
            old_node.prev.next = old_node.next
            old_node.next.prev = old_node.prev

            # Append it to the end
            new_node = Node(key, value)
            new_node.next = self.tail
            new_node.prev = self.tail.prev
            self.tail.prev.next = new_node
            self.tail.prev = new_node
            
            self.cache[key] = new_node
            return value
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key].value = value

            # Remove the previous instance
            old_node = self.cache[key]
            old_node.prev.next = old_node.next
            old_node.next.prev = old_node.prev

            # Append it to the end
            new_node = Node(key, value)
            new_node.next = self.tail
            new_node.prev = self.tail.prev
            self.tail.prev.next = new_node
            self.tail.prev = new_node
            
            self.cache[key] = new_node
        else:
            if len(self.cache) == self.capacity:

                # Remove the last instance
                old_node = self.head.next
                old_node.prev.next = old_node.next
                old_node.next.prev = old_node.prev

                self.cache.pop(old_node.key)

                # Insert the new node
                new_node = Node(key, value)
                new_node.next = self.tail
                new_node.prev = self.tail.prev
                self.tail.prev.next = new_node
                self.tail.prev = new_node

                self.cache[key] = new_node
            else:
                new_node = Node(key, value)
                new_node.next = self.tail
                new_node.prev = self.tail.prev
                self.tail.prev.next = new_node
                self.tail.prev = new_node

                self.cache[key] = new_node


        
