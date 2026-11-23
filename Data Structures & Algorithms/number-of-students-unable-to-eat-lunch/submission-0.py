class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        for sandwich in sandwiches:
            for i in range(len(students)):
                # print("i:", i, "sandwich:", sandwich, students)
                if sandwich == students[0]:
                    students = students[1:]
                    break
                elif i == len(students) - 1:
                    return len(students)
                else:
                    end = students[0]
                    students = students[1:]
                    students.append(end)
        return len(students)