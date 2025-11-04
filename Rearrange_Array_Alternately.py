# Rearrange Array Alternately

def rearrange_array_alternately(arr):
    result = []
    i, j = 0, len(arr) - 1
    while i <= j:
        if i != j:
            result.append(arr[j])
            result.append(arr[i])
        else:
            result.append(arr[i])
        i += 1
        j -= 1
    return result

array_input_data_1 = [1, 2, 3, 4, 5, 6, 7]
array_input_data_2 = [10, 20, 30, 40, 50, 60]
array_input_data_3 = [1, 2]
array_input_data_4 = [1]
array_input_data_5 = []

print("Case1: Re-arrange the array: ", rearrange_array_alternately(array_input_data_1))
print("Case2: Re-arrange the array: ", rearrange_array_alternately(array_input_data_2))
print("Case3: Re-arrange the array: ", rearrange_array_alternately(array_input_data_3))
print("Case4: Re-arrange the array: ", rearrange_array_alternately(array_input_data_4))
print("Case5: Re-arrange the array: ", rearrange_array_alternately(array_input_data_5))

# Time Complexity: O(n/2)
# Space Complexity: O(1)