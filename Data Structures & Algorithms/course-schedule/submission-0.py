class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preqMap = {i:[] for i in range(numCourses)}
        for crs, pre in prerequisites:
            preqMap[crs].append(pre)
        
        visitSet = set()

        def dfs(crs):
            if crs in visitSet:
                return False
            if preqMap[crs] == []:
                return True
            
            visitSet.add(crs)
            for pre in preqMap[crs]:
                if not dfs(pre): return False
            visitSet.remove(crs)
            preqMap[crs] = []
            return True
        
        for crs in range(numCourses):
            if not dfs(crs): return False
        return True