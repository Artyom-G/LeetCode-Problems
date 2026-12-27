#Time Complexity: O(1)
#Space Complexity: O(n)
#Approach: Linked List, HashMap
class LRUCache:
    class Node:
        def __init__(self, key=0, val=0):
            self.key = key
            self.val = val
            self.prev = None
            self.next = None

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.map = {}  
        self.head = self.Node()  
        self.tail = self.Node() 
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        prev, nxt = node.prev, node.next
        prev.next, nxt.prev = nxt, prev

    def _add(self, node):
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node

    def get(self, key: int) -> int:
        if key in self.map:
            node = self.map[key]
            self._remove(node)
            self._add(node)
            return node.val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            node = self.map[key]
            node.val = value
            self._remove(node)
            self._add(node)
        else:
            if len(self.map) >= self.capacity:
                lru = self.tail.prev
                self._remove(lru)
                del self.map[lru.key]
            new_node = self.Node(key, value)
            self.map[key] = new_node
            self._add(new_node)



# Time Complexity: O(1) for all ops
# Space Complexity: O(n)
# Approach: Hash-map, Linked List
class LRUCache:
    class LinkedList:
        def __init__(self, key, val, next_used=None, prev_used=None):
            self.key = key
            self.val = val
            self.next_used = next_used
            self.prev_used = prev_used

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.map = {}
        self.most_used = None
        self.least_used = None

    def get(self, key: int) -> int:
        if key in self.map:
            node = self.map[key]

            if node == self.most_used:
                return node.val

            if node == self.least_used:
                self.least_used = node.prev_used

            if node.next_used:
                node.next_used.prev_used = node.prev_used
            if node.prev_used:
                node.prev_used.next_used = node.next_used

            node.next_used = self.most_used
            node.prev_used = None
            self.most_used.prev_used = node
            self.most_used = node

            return node.val
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            node = self.map[key]
            node.val = value
            self.get(key)
        else:
            node = self.LinkedList(key, value)
            self.map[key] = node

            node.next_used = self.most_used

            if self.most_used:
                self.most_used.prev_used = node

            self.most_used = node

            if self.least_used is None:
                self.least_used = node

            if len(self.map) > self.capacity:
                node = self.least_used
                self.least_used = node.prev_used

                if self.least_used:
                    self.least_used.next_used = None

                del self.map[node.key]

                if self.least_used is None:
                    self.most_used = None
