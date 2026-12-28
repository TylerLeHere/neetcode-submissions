class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        n = len(edges)
        parent = list(range(n + 1))

        # Find the root of a node
        def find(node):
            while node != parent[node]:
                node = parent[node]

            return node

        # Merge two connected components
        def union(u, v):
            rootU = find(u)
            rootV = find(v)

            # Already connected
            if rootU == rootV:
                return False

            # Merge the groups
            parent[rootV] = rootU

            return True

        # Process each edge
        for u, v in edges:
            if not union(u, v):
                return [u, v]

        return []