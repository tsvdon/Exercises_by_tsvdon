# worthy_task :)

import time

# input
nums = [int(x) for x in input().split()]
target_num = int(input())

# logic and output
start_time = time.time()
while nums:
    first_num = nums[0]
    second_num = target_num - first_num
    if second_num == first_num:
        nums.remove(first_num)
        continue
    if second_num in nums:
        print(f"{first_num} + {second_num} = {first_num + second_num}")
        nums.remove(first_num)
        nums.remove(second_num)
    else:
        nums.remove(first_num)
end_time = time.time()
print(f"Time range: {end_time - start_time}")