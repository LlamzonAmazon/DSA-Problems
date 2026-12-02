class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        if not n:
            return True
        
        # Trees: No Cycles, connected
        # Use DFS to check for cycles

        # Initialize adjacency list
        adj = { i:[] for i in range(n)} 
        for s, t in edges: # NON-DIRECTED - both directions
            adj[s].append(t)
            adj[t].append(s)

        visited = set()

        def dfs(node, prev):

            if node in visited:
                return False

            visited.add(node)

            for neighbor in adj[node]: # Try to find a node in visited usign DFS
                if neighbor == prev: # Skip previous node
                    continue
                if not dfs(neighbor, node): # Check all neighbors
                    return False
            return True

        return dfs(0, -1) and len(visited) == n