class Solution:

    def encode(self, strs: List[str]) -> str:
        # no need to store the number of strings,just need to store the length of each string at
        #the start 
        encoded_string = ""
        for i in strs:
            #for example 5
            encoded_string += str(len(i))
            encoded_string  +="#"
            encoded_string += i
        return encoded_string



    def decode(self, s: str) -> List[str]:
        list_of_strings=[]
        i = 0
        integer = ""
        # not handling multi digit characters change that 
        while i < len(s):
            if s[i] == "#":
                
                start = i + 1
                end = (int(integer)) + (start)
                new_word = s[start:end]
                list_of_strings.append(new_word)
                integer = ""
                new_word = ""
                i = end
            else:
                integer += s[i]
                i += 1
                
        return list_of_strings
