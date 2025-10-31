nums = list(map(int, input().split()))
goal = len(nums) - 1
for i in range(len(nums)-2, -1, -1):
    if i + nums[i] >= goal:
        goal = i
print(goal == 0)
