class TrieNode:
    def __init__(self):

        self.children = {}
        self.is_end_of_word = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        

    def addWord(self, word: str) -> None:

        current = self.root

        for char in word:

            if char not in current.children:
                current.children[char] = TrieNode()

            current = current.children[char]

        current.is_end_of_word = True

    def search(self, word: str) -> bool:

        def dfs(index, node):

            if index == len(word):
                return node.is_end_of_word

            char = word[index]

            if char == ".":

                for child in node.children.values():
                    if dfs(index+1, child):
                        return True
                return False

            if char not in node.children:
                return False

            return dfs(index+1, node.children[char])
        return dfs(0, self.root)
        

if __name__ == "__main__":

    wordDictionary = WordDictionary();
    print(wordDictionary.addWord("bad"));
    print(wordDictionary.addWord("dad"));
    print(wordDictionary.addWord("mad"));
    print(wordDictionary.search("pad")); # return False
    print(wordDictionary.search("bad")); # return True
    print(wordDictionary.search(".ad")); # return True
    print(wordDictionary.search("b..")); # return True