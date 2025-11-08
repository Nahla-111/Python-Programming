import numpy as np

numbers_array = np.array([10,20,30,40])
for number in numbers_array:
    print(number)

#2d
table_array= np.array([
    [1,2],
    [3,4]
])
for row in table_array:
    print(row)

    #nested loop to access each element
    for row in table_array:
        for item in row:
            print(item)

three_d_array =np.array([
  [
    [1,2],
    [3,4]
],
[
    [5,6],
    [7,8]
    ]
])

for block in three_d_array:
    for row in block:
        for item in row:
            print(item)
# nditer() function - numpy iterator
#create a 2-D array with student marks
student_marks_table= np.array([[85,90,95],
                              [88,92,96]])
for score in np.nditer(student_marks_table_array):
    print(score)
