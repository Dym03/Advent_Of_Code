def part1(nums, keys_set):
    for n in nums:
        if (2020 - n) in keys_set:
            return n * (2020 - n)
    return -1
def part2(nums, keys_set):
    for num in nums:
        for num2 in nums[1:]:
            if (2020 - num - num2) in keys_set:
                return num * num2 * (2020 - num - num2)
    return -1

if __name__ == "__main__":
    with open("input.txt", "r") as file:
        input = file.read().rstrip()
        nums = []
        keys_set = {}
        for line in input.splitlines():
            number = int(line)
            nums.append(number)
            keys_set[number] = True

        
        # print(part1(nums, keys_set))
        print(part2(nums, keys_set))

