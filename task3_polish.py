def filter_even(nums):
    """docstring"""
    res = []
    for n in nums:
        if nums[n] % 2 == 0:
            res.append(nums[n])
    return res