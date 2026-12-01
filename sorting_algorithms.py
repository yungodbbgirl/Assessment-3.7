def quick_sort(arr):
    if len(arr) <= 1:
        return arr.copy()
    pivot = arr[-1]
    left = [x for x in arr[:-1] if x <= pivot]
    right = [x for x in arr[:-1] if x > pivot]
    return quick_sort(left) + [pivot] + quick_sort(right)


full_name = "BB.GIRL YUNGOD"
valid_parts = [part for part in full_name.split() if part.isalpha()]
combined_letters = "".join(valid_parts).upper()

unsorted_letters = []
seen = set()
for ch in combined_letters:
    if ch not in seen:
        seen.add(ch)
        unsorted_letters.append(ch)

sorted_letters = quick_sort(unsorted_letters)

print("Unsorted array:", unsorted_letters)
print("Sorted array:  ", sorted_letters)