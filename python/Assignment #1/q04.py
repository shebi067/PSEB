# Q4. Merge without duplicates. Write merge_unique(list1, list2) that joins two lists, keeps
# each value once (use a loop and not in, not set()) and returns them sorted.
# Test: merge_unique([3, 1, 5], [5, 2, 3]) → [1, 2, 3, 5]


def merge_unique(list1, list2):
    merge_list = set()

    for item in list1:
        merge_list.add(item)
    for item in list2:
        merge_list.add(item)

    return list(merge_list)

a = [3,1,5]
b=[5,2,3]

print(merge_unique(a,b))    



