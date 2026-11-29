from collections import defaultdict

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        required_courses = defaultdict(list) # course -> required courses

        for current_course, required_course in prerequisites:
            required_courses[current_course].append(required_course)
        
        completed_courses = set()

        while len(completed_courses) < numCourses:
            progress = False

            for i in range(numCourses):
                if i in completed_courses:
                    continue
                
                for requirement in required_courses[i]:
                    if requirement not in completed_courses:
                        break
                else:
                    progress = True
                    completed_courses.add(i)

            if not progress:
                return False
            
        return True
            
                
                