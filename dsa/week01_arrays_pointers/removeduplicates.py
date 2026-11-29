def removeduplicates(lst):
    i=0
    for j in range(1,len(lst)):
        if lst[j]!=lst[i]:
            i+=1
            lst[i]=lst[j]
    return i+1
lst = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
print(removeduplicates(lst))