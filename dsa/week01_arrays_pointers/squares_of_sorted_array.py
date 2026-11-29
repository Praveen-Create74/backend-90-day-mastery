def squares_of_sorted(arr):
    l,r=0,len(arr)-1
    res=[0]*len(arr)
    pos=r
    while l<=r:
        if abs(arr[l])>abs(arr[r]):
            res[pos]=arr[l]**2
            pos-=1
            l+=1
        else:
            res[pos]=arr[r]**2
            pos-=1
            r-=1
    return res
arr=[-4,-1,0,3,10]
print(squares_of_sorted(arr))