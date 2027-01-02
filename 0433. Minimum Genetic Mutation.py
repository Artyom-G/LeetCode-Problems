# Time Complexity: O(n*m) where n is the len(bank) and m is len(startGene)
# Space Complexity: O(n*m)
# Approach: BFS
class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: list[str]) -> int:
        bank = set(bank)
        
        def geneNeighbours(gene):
            neighbours = []
            for i in range(len(gene)):
                for c in ["A", "C", "T", "G"]:
                    _gene = gene[:i] + c + gene[i+1:]
                    if _gene in bank:
                        neighbours.append(_gene)
            return neighbours
        
        q = deque([(startGene, 0)])
        visited = {startGene}
        while len(q) != 0:
            gene, steps = q.popleft()
            if gene == endGene:
                return steps
            for _gene in geneNeighbours(gene):
                if _gene in visited:
                    continue
                q.append((_gene, steps+1))
                visited.add(_gene)
        return -1

