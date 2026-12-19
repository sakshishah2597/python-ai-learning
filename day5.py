# day5
marks = []
for i in range(1, 11):
    print("Enter marks for subject", i, ":")
    marks.append(int(input()))
print("Highest marks:", max(marks))
print("Lowest marks:", min(marks))
average_marks = sum(marks) / len(marks)
print("Average marks:", average_marks)
marks_above_average = [mark for mark in marks if mark > average_marks]
print("Marks above average:", marks_above_average)
