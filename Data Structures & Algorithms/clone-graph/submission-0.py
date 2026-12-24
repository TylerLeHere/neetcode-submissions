"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        #Using map (old -> new)
        #When we see a node, we create its copy
        #If we see the same node again, we reuse the already created copy
        #If we see the node again, we reuse the already-created copy
        #THis avaids infinite loops and ensure each node is cloned exaclty once. 

        #DFS help us explore and clonse all connected nodes
        
        oldtonew = {}

        def dfs(node):
            if node in oldtonew:
                return oldtonew[node]
            copy = node.val
            newNode = Node(copy)
            oldtonew[node] = newNode
            for eachNei in node.neighbors:
                #Recursively clone all neighbors and add them to the list
                newNode.neighbors.append(dfs(eachNei))
            return newNode
        if not node:
            return None
        else:
            return dfs(node)
        

        