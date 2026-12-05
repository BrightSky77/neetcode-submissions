class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()
        
    def insert(self, word: str) -> None:
        cur = self.root
        for w in word:
            if w not in cur.children:
                cur.children[w] = TrieNode()
            cur = cur.children[w]
        cur.isEnd = True
    
    def _find(self,ws):
        cur = self.root
        for w in ws:
            if w not in cur.children:
                return None
            cur = cur.children[w]
        return cur

    def search(self, word: str) -> bool:
        res = self._find(word)
        return True if res is not None and res.isEnd else False

    def startsWith(self, prefix: str) -> bool:
        res = self._find(prefix)
        return True if (res is not None) else False

        
        