class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        s1 = {}

        for char in s:
            if char in s1:
                s1[char] += 1
            else:
                s1[char] = 1

        for char in t:
            if char not in s1:
                return False
            else:
                s1[char] -= 1
                if s1[char] == 0:
                    del s1[char]
        if s1:
            return False

        return True
        
        