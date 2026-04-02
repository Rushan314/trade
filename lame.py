a = int(input())
b = int(input())
c = int(input()) 
progressive = [a + (i - 1) * b for i in range(1, c + 1)]
print(*progressive)