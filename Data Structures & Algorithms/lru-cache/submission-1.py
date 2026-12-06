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
        node_nxt = node.next
        node_nxt.prev, node_prev.next = node_prev,node_nxt
        del self.cache[node.key]
        
    def insert(self,node):
        last = self.right.prev
        last.next, node.prev = node,last
        node.next, self.right.prev = self.right,node
        self.cache[node.key] = node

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
            self.insert(node)
            return
            
        if len(self.cache) == self.cap:
            least_used_node = self.left.next
            self.remove(least_used_node)
            self.insert(node)
        
        else:
            self.insert(node)

        



        
    
    
