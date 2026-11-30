#cisc121 assignment 2

#distinct
def solution(A):
    if not A:
        return 0
    A=sorted(A)

    num=1

    for i in range(1,len(A)):
        if A[i]!=A[i-1]:
            num+=1

    return num

#absdistinct
def solution(A):
    low,high=0,len(A)-1
    count=0

    while low<=high:
        count+=1
        a,b=abs(A[low]),abs(A[high])

        if a>=b:
            while low>=high and abs(A[low])==a:
                low+=1
        if b>=a:
            while low<=high and abs(A[high])=b:
                hi-=1

    return count

#min abs sum of 2
def solution(A):
    A=sorted(A)
    low,high=0,len(A)-1
    best=abs(A[low]+A[high])

    while low<=high:
        s=A[low]+A[high]
        best=min(best,abs(s))

        if best==0:
            break
        elif s<0:
            low+=1
        else:
            high-=1

    return best

#triangle
def solution(A):
    A=sorted(A)
    for i in range(len(A)-2):
        if A[i]+A[i+1]>A[i+2]:
            return 1
    return 0

#max product of 3
def solution(A):
    A=sorted(A)
    three_large=A[-1]*A[-2]*A[-3]
    two_small_and_large=A[0]*A[1]*A[-1]

    return max(three_large, two_small_and_large)