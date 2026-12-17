class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = []

        for i in range(len(strs)):
            flag = True
            temp = [strs[i]]
            if i == 0:
                anagrams.append(temp)
                continue
            for j in range(len(anagrams)):
                if self.checkAnagram(strs[i], anagrams[j][0]):
                    anagrams[j].append(strs[i])
                    flag = False
                    break
            if flag:
                anagrams.append(temp)

        return anagrams
            
    def checkAnagram(self, word1: str, word2: str) -> bool:
        if len(word1) != len(word2):
            return False

        count = [0] * 26
        for i in range(len(word1)):
            count[ord(word1[i]) - ord('a')] += 1
            count[ord(word2[i]) - ord('a')] -= 1

        for val in count:
            if val != 0:
                return False
        return True



        