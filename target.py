#讀取輸入
nums = list(map(int, input().split(",")))
target = int(input())

#這裡用dictionary來記錄每個數字的索引，可能會比較快
num_indices = {}
for i, num in enumerate(nums):
    #檢查數字在不在裡面，如果沒有在裡面就新增進num_indices他的num還有[i]，如果有兩個相同的值則在index比較大的就只append(i)
    if num not in num_indices:
        num_indices[num] = []
    num_indices[num].append(i)
    
results = []
#遍歷每個數字
for i, num in enumerate(nums):
    complement = target - num
    
    #檢查有沒有存在可以互補的數字
    if complement in num_indices:
        #找出所有可以配對的索引
        for j in num_indices[complement]:
            if i < j:
                results.append((i, j))
                
results.sort(key = lambda x: (x[1], x[0])) #排序依據的是每個元素的第二個值(j)還有第一個值(i)

for i, j in results:
    print(f"{i},{j}")
