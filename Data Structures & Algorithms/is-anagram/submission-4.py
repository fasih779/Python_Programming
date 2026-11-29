class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ha = {}

# Count characters in s
        for n in s:
            ha[n] = ha.get(n, 0) + 1

# Decrease count for characters in t
        for x in t:
            if x in ha:
                ha[x] -= 1
            else:
                return False

# Check if all counts are zero
        for count in ha.values():
            if count != 0:
                return False

        return True