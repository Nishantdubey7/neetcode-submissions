class Solution:
    def findAllRecipes(self, recipes: List[str], ingredients: List[List[str]], supplies: List[str]) -> List[str]:
        adj = {}
        inDegree = [0] * len(recipes)

        for i, reqs in enumerate(ingredients):
            inDegree[i] = len(reqs)
            for item in reqs:
                if item not in adj:
                    adj[item] = []
                adj[item].append(i)

        queue = list(supplies)
        res = []
        head = 0

        while head < len(queue):
            item = queue[head]
            head += 1
            for i in adj.get(item, ()):
                inDegree[i] -= 1
                if inDegree[i] == 0:
                    res.append(recipes[i])
                    queue.append(recipes[i])

        return res
