class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        def explore(path, index):
            res.append(path[:])

            for i in range(index, len(nums)):
                path.append(nums[i])
                explore(path, i+1)
                path.pop()




        explore([],0)
        return res
