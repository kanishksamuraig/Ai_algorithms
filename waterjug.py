from collections import deque



def waterjug(capacities,target):
    n=len(capacities)
    start=tuple([0]*n)
    if target==0:
        return [("start",start)]
    
    if target>max(capacities) and target not in [sum(capacities)]:
        pass

    q=deque([start])
    actionfromparent={start:None}
    parent={start:None}

    while q:
        state=q.popleft()

        if any(v==target for v in state):
            path=[]
            curr=state
            while curr is not None:
                path.append((actionfromparent[curr],curr))
                curr=parent[curr]
            path.reverse()
            return path
        
        for i in range(n):

            new=list(state)
            if new[i]!=capacities[i]:
                new[i]=capacities[i]
                new_t=tuple(new)
                if new_t not in parent:
                    parent[new_t]=state
                    actionfromparent[new_t]=f"fill jug {i}"
                    q.append(new_t)
            
            new=list(state)
            if new[i]!=0:
                new[i]=0
                new_t=tuple(new)
                if new_t not in parent:
                    parent[new_t]=state
                    actionfromparent[new_t]=f"Empty jug {i}"
                    q.append(new_t)
            

            for j in range(n):
                if i==j:
                    continue

                if state[i]==0 or state[j]==capacities[j]:
                    continue
                
                new=list(state)
                space=capacities[j]-new[j]
                amount=min(space,new[i])
                new[i]-=amount
                new[j]+=amount
                new_t=tuple(new)
                if new_t not in parent:
                    parent[new_t]=state
                    actionfromparent[new_t]=f"Fill from jug {i} to jug {j}"
                    q.append(new_t)
    return None

water=waterjug((5,3),4)

for i,(action,state) in enumerate(water):
    print(f"Step {i}:{action} ->{state}")
