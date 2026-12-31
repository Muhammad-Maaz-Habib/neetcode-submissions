class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        d = []
        for i in range(len(text1)+1):
            d.append([-1 for j in range(len(text2)+1)])
        for i in range(len(text1)+1):
            for j in range(len(text2)+1):
                if i == 0 or j == 0:
                    d[i][j] = 0
                elif text1[i-1] == text2[j-1]:
                    d[i][j] = 1 + d[i-1][j-1]
                else:
                    d[i][j] = max(d[i-1][j], d[i][j-1])
        return d[len(text1)][len(text2)]
        
        