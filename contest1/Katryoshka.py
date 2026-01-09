n, m, k = map(int, input().split())
mouth = min(m, k, n)  
n -= mouth
m -= mouth
k -= mouth
no_mouth = min(n // 2, k)
print(mouth + no_mouth)