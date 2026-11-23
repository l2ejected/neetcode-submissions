class Solution:
    def isPalindrome(self, string: str) -> bool:
        cleaned_str = ""
        for s in string:
            if s.isalnum():
                cleaned_str += s
        remove_spaces = cleaned_str.strip(" ")
        remove_spaces = remove_spaces.lower()
        j = len(remove_spaces) - 1
        for i in range(len(remove_spaces)):
            # print(remove_spaces[i], remove_spaces[j])
            if i == j:
                return True
            if(remove_spaces[i] == remove_spaces[j]):
                j = j - 1
            else:
                return False
        return True