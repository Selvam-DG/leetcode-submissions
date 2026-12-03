class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:

        # 1. Assign unique groups to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # 2. Create item and group graphs
        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(m)]

        item_indegree = [0] * n
        group_indegree = [0] * m

        for i in range(n):
            for prev in beforeItems[i]:
                item_graph[prev].append(i)
                item_indegree[i] += 1

                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        # 3. Topological sort using Kahn's algorithm
        def topo_sort(graph, indegree):
            queue = deque(
                i for i in range(len(indegree))
                if indegree[i] == 0
            )
            order = []

            while queue:
                node = queue.popleft()
                order.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        queue.append(nei)

            return order if len(order) == len(indegree) else []

        item_order = topo_sort(item_graph, item_indegree)
        group_order = topo_sort(group_graph, group_indegree)

        # 4. Check for cycles
        if not item_order or not group_order:
            return []

        # 5. Collect sorted items by group
        grouped_items = defaultdict(list)

        for item in item_order:
            grouped_items[group[item]].append(item)

        # 6. Combine items according to group order
        result = []

        for g in group_order:
            result.extend(grouped_items[g])

        return result