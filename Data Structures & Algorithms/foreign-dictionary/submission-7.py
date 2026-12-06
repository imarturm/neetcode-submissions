class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = defaultdict(list)
        indeg = {c: 0 for word in words for c in word}

        for word1, word2 in zip(words, words[1:]):
            if len(word1) > len(word2) and word1.startswith(word2):
                return ""
            for c1, c2 in zip(word1, word2):
                if c1 != c2:
                    adj[c1].append(c2)
                    indeg[c2] += 1
                    break
        
        order = [c for c in indeg if indeg[c] == 0]
        queue = deque(c for c in indeg if indeg[c] == 0)
        while queue:
            c = queue.popleft()
            for neighbor in adj[c]:
                indeg[neighbor] -= 1
                if indeg[neighbor] == 0:
                    order.append(neighbor)
                    queue.append(neighbor)
        return "" if len(order) != len(indeg) else "".join(order)
