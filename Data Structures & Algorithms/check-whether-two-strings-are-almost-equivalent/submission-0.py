class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        diff = [0] * 26
        for a, b in zip(word1, word2):
            diff[ord(a) - ord('a')] += 1
            diff[ord(b) - ord('a')] -= 1
        return all(abs(x) <= 3 for x in diff)
