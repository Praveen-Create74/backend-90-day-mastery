def movezeros(nums):
    write=0
    for read in range(len(nums)):
        if nums[read]!=0:
            nums[write],nums[read]=nums[read],nums[write]
            write+=1
    return nums
nums = [0, 1, 0, 3, 12]
print(movezeros(nums))

