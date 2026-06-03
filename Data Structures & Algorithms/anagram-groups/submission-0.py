class Solution:

    def isAnagram(a, b):
        char_count = {}
        for i in a:
            char_count[i] = char_count.get(i, 0) + 1
        
        for j in b: 
            if j in char_count:
                char_count[j] -= 1
            
            if char_count[j] == 0:
                del char_count[j]
        return [a, b] if len(char_coun) == 0 else []

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # final = []
        # for i in range(len(strs)):
        #     final.append(isAnagram(strs[i], strs[i + 1]))
        # return final
        group_anagram = {}
        for s in strs:
            str = ''.join(sorted(s))

            if str in group_anagram:
                group_anagram[str].append(s)
            else:
                group_anagram[str] = [s]
        return list(group_anagram.values())

        

            

        