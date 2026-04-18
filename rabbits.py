def solution(n,k):
    a,b=1,1
    for i in range(n-2):
        a,b= b,b+a*k
    return b
print(solution(5,3))
























