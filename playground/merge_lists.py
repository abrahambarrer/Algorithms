def my_solution(list1, list2):
    max_lst = list1
    min_lst = list2

    if list1[-1] <= list2[-1]:
         max_lst = list2
         min_lst = list1

    merged_lst = []

    max_list_index = 0
    min_list_index = 0

    while min_list_index < len(min_lst):
        if min_lst[min_list_index] < max_lst[max_list_index]:
            merged_lst.append(min_lst[min_list_index])
            min_list_index += 1
        else:
            merged_lst.append(max_lst[max_list_index])
            max_list_index += 1

    for i in range(max_list_index, len(max_lst)):
         merged_lst.append(max_lst[i])

    return merged_lst

def feedback_ia(list1, list2):
    merged_lst = []
    i = 0
    j = 0

    while i < len(list1) and j < len(list2):
        if list1[i] < list2[j]:
            merged_lst.append(list1[i])
            i += 1
        else:
            merged_lst.append(list2[j])
            j += 1

    merged_lst.extend(list1[i:])
    merged_lst.extend(list2[j:])

    return merged_lst

def main():
    list1 = [2, 10, 15, 28, 30]
    list2 = [1, 15, 20, 21, 32]

    print(feedback_ia(list1, list2))

if __name__ == '__main__':
    main()