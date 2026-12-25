class LLNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.head = LLNode(None,None)
        self.tail = LLNode(None,None)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.map = {}
        self.capacity = capacity
        self.size = 0
    
    def update(self,node):
        node.prev.next = node.next
        node.next.prev = node.prev
        
        node.prev = self.head
        node.next = self.head.next

        self.head.next = node
        node.next.prev = node

    def get(self, key: int) -> int:
        if self.tail.prev == self.head:
            return -1
        if key not in self.map:
            return -1
        node = self.map[key]
        self.update(node)
        # node.prev.next = node.next
        # node.next.prev = node.prev
        
        # node.prev = self.head
        # node.next = self.head.next

        # self.head.next = node
        # node.next.prev = node

        return node.value

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            node = self.map[key]
            node.value = value
            self.update(node)
            return None
        newNode = LLNode(key, value)
        self.map[key] = newNode
        
        newNode.prev = self.head
        newNode.next = self.head.next
        self.head.next = newNode
        newNode.next.prev = newNode

        self.size += 1

        if self.size > self.capacity:
            remove = self.tail.prev
            remove.prev.next = self.tail
            self.tail.prev = remove.prev

            self.map.pop(remove.key)
            self.size -= 1



        
