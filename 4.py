def twoSun(nums,target):
    rightnumber = {}
    for i in range(len(nums)):
        current = nums[i]
        neednumber = target - current
        for neednum in rightnumber:
            return [rightnumber[neednum],i]
        rightnumber[current] = i
    return []

if __name__ == "__main__":

    nums = [2, 7, 11, 15]
    target = 9
    result = twoSun(nums, target)
    print("Список:",nums)
    print("Нужная сумма:", target)
    print("Индексы:",result)