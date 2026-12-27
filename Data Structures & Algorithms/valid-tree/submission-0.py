class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        #What amkes the nodes/graph a valid tree
        #No cycle and everynode must be able to visit from other node
        #Un directed, no dependencies?

        #First create an ajacent lists
        adj = {}
        for i in range(n):
            adj[i] = []
        
        #Append its edges:
        for node, itsNeighbor in edges:
            adj[node].append(itsNeighbor)
            adj[itsNeighbor].append(node) #Because it is undirected
        
        visit = set()
        
        def dfs(node, parent):
            if node in visit:
                return False
            #Start the dfs path
            visit.add(node)
            for eachNeighbor in adj[node]:
                if eachNeighbor == parent:
                    #Want to ignore?
                    continue
                
                #Continue recursively if it does not returm
                if dfs(eachNeighbor,node) == False:
                    return False
                
            return True
            

        

        #Check that there is no cycles and everything connected
        result = dfs(0, -1) and len(visit) == n
        return result
            
        

        