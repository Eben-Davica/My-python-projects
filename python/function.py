def multiple_print(string, n, bad_words):
    if string in bad_words:
        return
    print(string * n)
    print()


def merge(list1, list2, use_sort=False):
   
    if use_sort:
        merged = list1 + list2
        merged.sort()
        return merged

    index1 = 0
    index2 = 0
    merged = []

    # Manual merge by walking both lists simultaneously (part b)
    while index1 < len(list1) and index2 < len(list2):
        if list1[index1] <= list2[index2]:
            merged.append(list1[index1])
            index1 += 1
        else:
            merged.append(list2[index2])
            index2 += 1

    # Append any remaining elements from either list
    if index1 < len(list1):
        merged.extend(list1[index1:])
    if index2 < len(list2):
        merged.extend(list2[index2:])

    return merged


def merge_with_sort(list1, list2):
    """Convenience wrapper explicitly showcasing part (a)."""
    return merge(list1, list2, use_sort=True)


def merge_without_sort(list1, list2):
    """Convenience wrapper explicitly showcasing part (b)."""
    return merge(list1, list2, use_sort=False)