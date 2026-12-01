class Solution:
    def partition(self, s: str) -> List[List[str]]:
        #Backtracking We build the partition from left to right
        # At any starting index i, we ask Where should I cut next

        part = [] #Current list of chosen substrings
        res = [] # all palindrom partitions

        #Define dfs where i is the start index of the next substring

        def dfs(i):
            if i == len(s):
                #The whole string has been partitioned -> add a copy to res
                res.append(part[:])
                return
            #Iterate every other char
            for j in range(i, len(s)):
                if self.isPalindrome(s, i, j):
                    part.append(s[i: j +1])
                    dfs(j + 1)
                    part.pop()
            
        
        dfs(0)
        return res
    
    def isPalindrome(self, s, left, right):
        while left < right:
            if s[left] != s[right]:
                return False
            left = left + 1
            right = right - 1
        return True



        