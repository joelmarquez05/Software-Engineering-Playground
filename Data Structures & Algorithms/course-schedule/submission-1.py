from collections import defaultdict, deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = defaultdict(list)
        indegree = [0] * numCourses

        for course, prerequisite in prerequisites:
            graph[prerequisite].append(course)
            indegree[course] += 1
        
        completed = 0
        queue = deque()

        for i, degree in enumerate(indegree):
            if degree == 0:
                queue.append(i)
                completed += 1
        
        while queue:
            current_course = queue.popleft()
            for freed_course in graph[current_course]:
                indegree[freed_course] -= 1

                if indegree[freed_course] == 0:
                    queue.append(freed_course)
                    completed += 1
        return completed == numCourses
            
                
                