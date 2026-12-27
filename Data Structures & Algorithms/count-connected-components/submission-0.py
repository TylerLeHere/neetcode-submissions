class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        #Isn't this similar to number of islands?
        #First build adjacent lists?
        adj = {}
        for i in range(n):
            adj[i] = []
        
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        #Track the number of visit set
        visit = set()

        def bfs(currentNode):
            queue = collections.deque()
            queue.append(currentNode)
            visit.add(currentNode)

            while queue:
                cur = queue.popleft()
                for nei in adj[cur]:
                    if nei not in visit:
                        queue.append(nei)
                        visit.add(nei)
                

        components = 0
        #You want to iterate through every node in the list
        for node in range(n):
            if node not in visit:
                #Run bfs for that node
                bfs(node)
                components += 1
        
        return components

        
        