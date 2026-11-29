class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count = [0] * 26

        if len(s) != len(t):
            return False

        for x in s:
            count[ord(x) - ord('a')] += 1

        for x in t:
            count[ord(x) - ord('a')] -= 1

        return all(c == 0 for c in count)