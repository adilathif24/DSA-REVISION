"""
DSA Revision — Original submitted Python attempts

These snippets preserve the user's submitted code. Improvements and explanations
should be documented separately; do not silently replace these attempts.
"""

# Problem 1 — Find the largest element
a = [10, 25, 7, 40, 15]
largest=a[0]
for i in range(len(a)):
    if(a[i]>largest):
        largest=a[i]
print(largest)


# Problem 2 — Find the smallest element
# First submitted attempt: built-in min()
a = [10, 25, 7, 40, 15]
print(min(a))


# Problem 3 — Find the second-largest distinct element
a = [10, 25, 7, 40, 15]
sortedlist=sorted(set(a))
print(sortedlist)
print(sortedlist[-2])


# Problem 4 — Reverse an array/list (using an extra list)
a = [10, 20, 30, 40, 50]
rev=[]
for i in range(len(a)-1,-1,-1):
    rev.append(a[i])
print(rev)


# Problem 4 — Reverse an array/list (two pointers, in-place)
def reversearray(a):
    left=0
    right=len(a)-1
    while(left<right):
        a[left],a[right]=a[right],a[left]
        left+=1
        right-=1
    return a
print(reversearray([12,90,89]))


# Problem 5 — Sum of array elements
a = [10, 20, 30, 40, 50]
sum=0
for i in a:
    sum=sum+i
print(sum)


# Problem 6 — Linear search
def linearsearch(a,target):
    for i in range(len(a)):
        if(a[i]==target):
            return i
            break
    return -1
print(linearsearch([10, 25, 7, 40, 15],40))


# Problem 7 — Count even and odd elements
a = [10, 25, 7, 40, 15, 22, 8]
Even=0
Odd=0
for i in range(len(a)):
    if(a[i]%2==0):
        Even+=1
    else:
        Odd+=1
print(Even,Odd)


# Problem 8 — Move zeroes to the end, keeping the same order
def moving_zeroes_at_end_with_following_same_sequence(a):
    start=0
    for end in range(len(a)):
        if(a[end]!=0):
            a[start],a[end]=a[end],a[start]
            start+=1
    return a
print(moving_zeroes_at_end_with_following_same_sequence([0, 1, 0, 3, 12]))


# Problem 9 — Remove duplicates from a sorted array (extra list approach)
a = [1, 1, 2, 2, 3, 4, 4, 5]
removedup=[]
for i in a:
    if(i not in removedup):
        removedup.append(i)
print(removedup)


# Problem 9 — Remove duplicates from a sorted array (two pointers, in-place)
def removing_dup_without_using_any_method_variables(a):
    start=0
    for end in range(1,len(a)):
        if(a[end]!=a[start]):
            start+=1
            a[start]=a[end]
    del a[start+1:]
    return a
print(removing_dup_without_using_any_method_variables([1,1,2,3,4]))


# Problem 10 — Left rotate by one
a = [10, 20, 30, 40, 50]
shifting=a[0]
for i in range(1,len(a)):
    a[i-1]=a[i]
    a[-1]=shifting
print(a)


# Problem 11 — Right rotate by one
a = [10, 20, 30, 40, 50]
if a:
    last = a[-1]
    for i in range(len(a) - 1, 0, -1):
        a[i] = a[i - 1]
    a[0] = last
print(a)
