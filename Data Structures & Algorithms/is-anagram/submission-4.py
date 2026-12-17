class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        di = {}
        for c in s:
            if c not in di:
                di[c] = 1
                continue
            di[c] += 1
        
        for c in t:
            if c not in di:
                return False
            
            if di[c] == 0:
                return False
            
            di[c] -= 1
        
        return True