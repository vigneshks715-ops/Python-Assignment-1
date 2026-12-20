# Question 2 Student mark analysis

marks_list = [78,35,92,40,61]
marks_tuple = tuple(marks_list)

print("Marks List:",marks_list)
print("Data type of marks_list:",type(marks_list))

print("Marks Tuple:",marks_tuple)
print("Data type of marks_tuple:",type(marks_list))

highest_mark = max(marks_list)
lowest_mark = min(marks_list)
print("Highest mark:",highest_mark)
print("Lowest mark:",lowest_mark)



count_at_least_40 = (
    int(marks_list[0] >= 40)
    + int(marks_list[1] >= 40)
    + int(marks_list[2] >= 40)
    + int(marks_list[3] >= 40)
    + int(marks_list[4] >= 40)
)
print("Number of students who scored at least 40:",count_at_least_40)

all_valid = (
    (0 <= marks_list[0] <= 100)
    and (0 <= marks_list[1] <= 100)
    and (0 <= marks_list[2] <= 100)
    and (0 <= marks_list[3] <= 100)
    and (0 <= marks_list[4] <= 100)
)
print("Are all marks between 0 and 100?:", all_valid)


marks_list[1] = 50
print("Modified Marks List:", marks_list)
