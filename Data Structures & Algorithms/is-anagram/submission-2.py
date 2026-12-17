class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s1 = {}
        s2 = {}

        for char in s:
            if char in s1:
                s1[char] += 1
            else:
                s1[char] = 1

        for char in t:
            if char not in s1:
                return False
            if char in s2:
                s2[char] += 1
            else:
                s2[char] = 1

        for char, count in s1.items():
            if char not in s2:
                return False
            elif count != s2[char]:
                return False

        return True
        
        