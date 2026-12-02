class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:

        graph = defaultdict(list)

        for i, j in pairs:
            graph[i].append(j)
            graph[j].append(i)

        s = list(s)
        visited = set()

        for i in range(len(s)):
            if i in visited:
                continue

            stack = [i]
            visited.add(i)
            indices = []

            # Find connected component
            while stack:
                node = stack.pop()
                indices.append(node)

                for neighbor in graph[node]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        stack.append(neighbor)

            # Sort indices and their characters
            indices.sort()
            chars = sorted(s[j] for j in indices)

            # Place smallest characters at smallest indices
            for j, ch in zip(indices, chars):
                s[j] = ch

        return ''.join(s)