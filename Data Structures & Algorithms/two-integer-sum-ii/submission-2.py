class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        index1 = 0
        index2 = len(numbers) - 1
        while index1 < index2:
            added = numbers[index1] + numbers[index2]            
            if added > target:
                index2 -= 1
            elif added < target:
                index1 += 1
            else:
                return [index1 + 1, index2 + 1]
        
        