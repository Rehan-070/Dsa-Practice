grid=[[1,3,4],[0,5,4],[1,7,7]]
row=len(grid)
col=len(grid[0])

# for i in range(row):
#     for j in range(col):
#         print(grid[i][j])


# print(grid[2][2])

#Directions
directions=[
    (0,1),#right
    (1,0),#down
    (0,-1),#left
    (-1,0)#up
]

#Problem:
# Count connected 1s
# 1 1 0
# 0 1 0
# 1 0 1
# 👉 Answer = 3 islands


def dfs(r,c):
    if c<0 or r<0 or c>=row or r>=col or grid[r][c]==0:
        return
    
    grid[r][c]=0

    for dr,dc in directions:
        dfs(r+dr,c+dc)





