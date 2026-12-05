class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # The idea is to use list of 26 length as a histogram for a given word
        res_dict = defaultdict(list) 
        res = []
        for i, word in enumerate(strs):
            # print(word, i)
            hist = [0] * 26 # a->0 z ->25
            for c in word:
                hist[ord(c)-ord('a')] += 1
                # print(c, hist)
            # need hashable something - take string
            # print("".join(map(str, hist)))
            res_dict[",".join(map(str, hist))].append(i) ### histogram is key, index in original list is value
        # now need resulting structure
        # print(res_dict)
        for group in res_dict.values():
            list_str = [strs[c] for c in group]
            res.append(list_str)

        return res    
        