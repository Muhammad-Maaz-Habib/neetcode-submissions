
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        seen = set()
        hashmap = {}
        def dfs (node):
            if node is not None:
                newnode = Node(node)
                hashmap[node] = newnode
                newnode.val = node.val
                seen.add(node)
                for neighbor in node.neighbors:
                    if neighbor in seen:
                        if newnode not in hashmap[neighbor].neighbors:
                            hashmap[neighbor].neighbors.append(newnode)
                        if hashmap[neighbor] not in newnode.neighbors:
                            newnode.neighbors.append(hashmap[neighbor])
                    if neighbor not in seen:
                        dfs(neighbor)
            else:
                return

        dfs(node)
        if hashmap:
            return hashmap[node]
        

        

