# Time Complexity: O(L) for all ops where L is the length of word
# Space Complexity: O(L) for all ops where L is the length of word
# Approach: Trie, Hashmap
class Trie:
    def __init__(self):
        self.transition = {}
        self.isLeaf = False

    def insert(self, word: str) -> None:
        if len(word) == 0:
            self.isLeaf = True
            return
        char = word[0]
        suffix = "" if len(word) == 1 else word[1:]
        if char not in self.transition:
            self.transition[char] = Trie()
        self.transition[char].insert(suffix)
        if len(suffix) == 0: 
            self.transition[char].isLeaf = True

    def search(self, word: str) -> bool:
        if len(word) == 0:
            return self.isLeaf
        char = word[0]
        if char in self.transition:
            return self.transition[char].search(word[1:])
        return False

    def startsWith(self, prefix: str) -> bool:
        if len(prefix) == 0:
            return True
        char = prefix[0]
        if char in self.transition:
            return self.transition[char].startsWith(prefix[1:])
        return False
# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)
