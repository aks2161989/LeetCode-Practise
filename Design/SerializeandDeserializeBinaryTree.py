# Definition for a binary tree node.
from collections import deque
import json


class TreeNode(object):
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Codec:

    def serialize(self, root):
        """Encodes a tree to a single string.
        
        :type root: TreeNode
        :rtype: str
        """
        result = []

        def dfs(node):

            if not node:
                result.append("N")
                return

            result.append(str(node.val))
            dfs(node.left)
            dfs(node.right)
        
        dfs(root)
        return ",".join(result)
        

    def deserialize(self, data):
        """Decodes your encoded data to tree.
        
        :type data: str
        :rtype: TreeNode
        """

        values = data.split(',')
        i = 0

        def dfs():

            nonlocal i
            value = values[i]
            i += 1

            if value == "N":
                return None

            node = TreeNode(int(value))
            node.left = dfs()
            node.right = dfs()
            return node
        return dfs()

def print_tree_list(root: TreeNode | None):
    if not root:
        print("[]")
        return

    result = []
    queue = deque([root])

    while queue:
        node = queue.popleft()
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)

    # Remove trailing None values
    while result and result[-1] is None:
        result.pop()

    # Convert Python's None to JSON's null without spaces
    print(json.dumps(result, separators=(",", ":")))


if __name__ == "__main__":
# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))
    tn1 = TreeNode(1)
    tn2 = TreeNode(2)
    tn3 = TreeNode(3)
    tn4 = TreeNode(4)
    tn5 = TreeNode(5)

    tn1.left = tn2
    tn1.right = tn3
    tn3.left = tn4
    tn3.right = tn5

    cod = Codec()
    ser = cod.serialize(tn1)
    print(ser)
    deser = cod.deserialize(ser)
    print_tree_list(deser)