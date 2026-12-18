class Solution:
    def mergeSimilarItems(self, items1: list[list[int]], items2: list[list[int]]) -> list[list[int]]:
        my_dict = dict(items1)
        for k, v in items2:
            if k in my_dict:
                my_dict[k] += v
            else:
                my_dict[k] = v
        return sorted(my_dict.items())