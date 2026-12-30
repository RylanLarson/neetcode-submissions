class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        anogram = {}

        for word in strs:
            key = "".join(sorted(word))

            if key in anogram:
                anogram[key].append(word)
            else:
                anogram[key] = [word]
        return list(anogram.values())