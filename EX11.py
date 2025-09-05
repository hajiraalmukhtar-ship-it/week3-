def swap_elements(lst, pos1, pos2):
    # Adjust for 1-based indexing
    pos1 -= 1
    pos2 -= 1
    # Swap using comma assignment
    lst[pos1], lst[pos2] = lst[pos2], lst[pos1]
    return lst

# Test cases
list1 = [23, 65, 19, 90]
pos1, pos2 = 1, 3
print(f"Original list: {list1}")
print(f"After swapping positions {pos1} and {pos2}: {swap_elements(list1, pos1, pos2)}")

list2 = [1, 2, 3, 4, 5]
pos1, pos2 = 2, 5
print(f"\nOriginal list: {list2}")
print(f"After swapping positions {pos1} and {pos2}: {swap_elements(list2, pos1, pos2)}")