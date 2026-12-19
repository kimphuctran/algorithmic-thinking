ahead = [4, 2, 2]
best = 0
for i in range(1, len(ahead)):
    if ahead[i] < ahead[best]:
        best = i
print("ABC"[best])
