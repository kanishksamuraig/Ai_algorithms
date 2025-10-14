from math import *



def alphabeta(depth,nodeindex,maximizing,values,alpha,beta,maxdepth):
    if depth==maxdepth:
        return values[nodeindex]
    

    if maximizing:
        best=-inf


        val=alphabeta(depth+1,nodeindex*2,False,values,alpha,beta,maxdepth)
        best=max(best,val)
        alpha=max(alpha,best)

        if alpha>=beta:
            return best

        val=alphabeta(depth+1,nodeindex*2+1,False,values,alpha,beta,maxdepth)
        best=max(best,val)
        alpha=max(best,alpha)

        return best
    else:
        best=inf
        

        val=alphabeta(depth+1,nodeindex*2,True,values,alpha,beta,maxdepth)
        best=min(val,best)
        beta=min(best,beta)


        if beta<=alpha:
            return best
        
        val=alphabeta(depth+1,nodeindex*2+1,True,values,alpha,beta,maxdepth)
        best=min(val,best)
        beta=min(beta,best)

        return best


values=[10,9,8,7,6,5,4,3]
maxdepth=log2(len(values))
print(alphabeta(0,0,True,values,-inf,inf,maxdepth))
