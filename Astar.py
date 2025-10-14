from math import inf
rows,cols=map(int,input("Enter the dimension of the grid").split())
start=tuple(map(int,input("Enter the start coordinates:").split()))
goal=tuple(map(int,input("Enter the goal coordinates:").split()))
grid=[list(map(int,input().split())) for _ in range(rows)]

def heuristics(A,B):
    return abs(A[0]-B[0])+abs(A[1]-B[1])

def neighbors(node):
    r,c=node
    for dr,dc in [(1,0),(-1,0),(0,1),(0,-1)]:
        nr=dr+r 
        nc=dc+c 
        if (0<=nr<rows and 0<=nc<cols and grid[nr][nc]==0):
            yield (nr,nc)


def Astarrecursive(openlist,gscore,camefrom):
    if not openlist:
        return None
    
    current=min(openlist,key=lambda x:gscore[x]+heuristics(x,goal))

    if current==goal:
        path=[]
        while current in camefrom:
            path.append(current)
            current=camefrom[current]
        path.append(start)
        return path[::-1]
    
    openlist.remove(current)

    for neighbor in neighbors(current):
        tentativescore=gscore[current]+1
        if tentativescore<gscore.get(neighbor,inf):
            gscore[neighbor]=tentativescore
            camefrom[neighbor]=current
            if neighbor not in openlist:
                openlist.append(neighbor)
    
    return Astarrecursive(openlist,gscore,camefrom)
print(Astarrecursive([start],{start:0},{}))
