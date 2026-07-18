class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        flag = False
        if len(s) == len(t):
            flag = True
        else:
            return False  

        hashmap_s = {}
        hashmap_t = {}
        for i in s:
            if hashmap_s.get(i) is None:
                hashmap_s[i] = 1
            else:
                hashmap_s[i] += 1
        for j in t:
            if hashmap_t.get(j) is None:
                hashmap_t[j] = 1
            else:
                hashmap_t[j] += 1
        
        for k in hashmap_s:
            if hashmap_s.get(k) == hashmap_t.get(k):
                flag = True
            else:
                return False
        return flag
