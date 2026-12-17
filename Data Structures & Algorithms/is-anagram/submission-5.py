class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        di = {}
        for c in s:
            di[c] = di.get(c, 0) + 1
        
        for c in t:
            if c not in di or di[c] == 0:
                return False
            di[c] -= 1
        return True
