class Node:

    def __init__(self, key, val):
        self.key, self.val = key, val
        self.prev = self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.hashmap = {}

        self.left, self.right = Node(0, 0), Node(0, 0)
        self.left.prev, self.left.next = None, self.right
        self.right.prev, self.right.next = self.left, None
        
    def remove(self, node):
        right = node.next
        left = node.prev
        node.prev.next = right
        node.next.prev = left

    def insert(self, node):
        right = self.left.next
        node.next = right
        node.prev = self.left
        self.left.next = node
        right.prev = node

    def get(self, key: int) -> int:
        if key in self.hashmap:
            self.remove(self.hashmap[key])
            self.insert(self.hashmap[key])
            return self.hashmap[key].val
        return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.hashmap:
            self.remove(self.hashmap[key])
        self.hashmap[key] = Node(key, value)
        self.insert(self.hashmap[key])

        if len(self.hashmap) > self.capacity:
            lru = self.right.prev
            self.remove(lru)
            del self.hashmap[lru.key]
        
