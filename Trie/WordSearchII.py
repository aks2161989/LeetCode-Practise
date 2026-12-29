class TrieNode:
    
    def __init__(self):
        self.children = {}
        self.word = None

class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:

        rows, cols = len(board), len(board[0])
        result = []
        root = TrieNode()

        for word in words:
            current = root
            for char in word:

                if char not in current.children:
                    current.children[char] = TrieNode()

                current = current.children[char]
            current.word = word

        def dfs(r, c, parent):

            if r < 0 or r >= rows or c < 0 or c >= cols:
                return

            char = board[r][c]


            if char == '#' or char not in parent.children:
                return

            node = parent.children[char]

            if node.word is not None:
                result.append(node.word)
                node.word = None

            board[r][c] = '#'

            dfs(r-1, c, node)
            dfs(r+1, c, node)
            dfs(r, c-1, node)
            dfs(r, c+1, node)

            board[r][c] = char

            if not node.children and node.word is None:
                del parent.children[char]

        for r in range(rows):
            for c in range(cols):

                if not root.children:
                    return result

                if board[r][c] in root.children:
                    dfs(r, c, root)

        return result

if __name__ == "__main__":
    sol = Solution()
    print(sol.findWords(board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]], words = ["oath","pea","eat","rain"]))