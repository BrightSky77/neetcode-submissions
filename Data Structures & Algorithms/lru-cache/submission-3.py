class Node:
    def __init__(self,key,value):
        self.key = key
        self.value = value
        self.prev = self.next = None

class LRUCache:
    def __init__(self,capacity):
        self.cap = capacity
        self.left, self.right = Node(0,0), Node(0,0)
        self.left.next,self.right.prev = self.right, self.left
        self.cache = {}
    
    def remove(self,node):
        node_prev = node.prev
        node_next = node.next
        node_next.prev, node_prev.next = node_prev, node_next
        
    def insert(self,node):
        node.next, node.prev = self.right,self.right.prev
        self.right.prev.next,self.right.prev = node, node 

    def get(self,key):
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            self.insert(node)
            return self.cache[key].value
        return -1

            
    def put(self,key,value):
        node = Node(key,value)
        if key in self.cache:
            self.remove(self.cache[key])
            
        elif len(self.cache) == self.cap:
            lru_cache = self.left.next
            self.remove(lru_cache)
            del self.cache[lru_cache.key]
        
        self.insert(node)
        self.cache[key] = node
        

        



        
    
    
