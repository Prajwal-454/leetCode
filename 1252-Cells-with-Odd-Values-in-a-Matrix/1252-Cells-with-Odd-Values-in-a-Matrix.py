class Solution:
    def oddCells(self,m:int,n:int,indices:List[List[int]])->int:
        matrix=[]
        for i in range(m):
            row=[]
            for j in range(n):
                row.append(0)
            matrix.append(row)
        for r,c in indices:
            for j in range(n):
                matrix[r][j]+=1
            for i in range(m):
                matrix[i][c]+=1
        odd_count=0
        for i in range(m):
            for j in range(n):
                if matrix[i][j]%2!=0:
                    odd_count+=1
        return odd_count