"""## Problem (2)
Assume you have a text file containing students’ data: ID, name, and four grades as follows:

123,Ahmed Naser,32,88,76,50

256,Khaled Ayman,82,62,44,26

891,Sara Majed,77,24,66,87

894,Sara Khaled,75,25,66,99

Write the following functions:
> a-read2Dictionary(): It reads the text file (students.txt) and returns a dictionary where each item’s key is the student’s ID, and the value is a list containing the name, and the grades. 

{'123': ['Ahmed Naser', 32.0, 88.0, 76.0, 50.0], '256': ['Khaled Ayman', 82.0, 62.0, 44.0, 26.0], '891': ['Sara Majed', 77.0, 24.0, 66.0, 87.0], '894': ['Sara Khaled', 75.0, 25.0, 66.0, 99.0]}

>b-	findMin(d): It receives a dictionary like the one created in (a) and returns ID, and name of the student who has the minimum average. 

>c-	unqFirstName(d): It receives a dictionary like the one created in (a) and returns the number of students that have unique first names.

>d-	convert2List(d): It receives a dictionary like the one created in (a) and returns two-dimensional list, where each item in the dictionary will be a row in the list including the key in the first column. 

[['123', 'Ahmed Naser', 32.0, 88.0, 76.0], ['256', 'Khaled Ayman', 82.0, 62.0, 44.0], ['891', 'Sara Majed', 77.0, 24.0, 66.0], ['894', 'Sara Khaled', 75.0, 25.0, 66.0]]

>e-	convert2Dictionary(d): It receives a dictionary like the one in (a) and creates another dictionary where the student’s name is the key and the average of the grades is the value for each item.

{'Ahmed Naser': 61.5, 'Khaled Ayman': 53.5, 'Sara Majed': 63.5, 'Sara Khaled': 66.25}

"""

# Problem 2 solution
# a-read2Dictionary


def read2Dictionary(file_name):
    """Read the file and return a dictionary with student ID as key and [name, grades] as value."""
    student_dict = {}
    with open(file_name, 'r') as file:
        for line in file:
            parts = line.strip().split(',')
            student_id = parts[0]
            name = parts[1]
            grades = [float(grade)
                      for grade in parts[2:]]  # Convert grades to float
            student_dict[student_id] = [name] + grades
    return student_dict
# b-findMin


def findMin(d):
    """Return the ID and name of the student with the minimum average."""
    min_avg = float('inf')
    min_student_id = ""
    min_student_name = ""
    for student_id, info in d.items():
        name = info[0]
        grades = info[1:]
        average = sum(grades) / len(grades)
        if average < min_avg:
            min_avg = average
            min_student_id = student_id
            min_student_name = name
    return min_student_id, min_student_name
# c-unqFirstName


def unqFirstName(d):
    """Return the number of students with unique first names."""
    first_name_count = {}
    for info in d.values():
        name = info[0]
        first_name = name.split()[0]
        if first_name in first_name_count:
            first_name_count[first_name] += 1
        else:
            first_name_count[first_name] = 1
            unique_first_names = 0
            
    unique_first_names = 0
    for count in first_name_count.values():
        if count == 1:
            unique_first_names += 1

    return unique_first_names
# d-convert2List


def convert2List(d):
    """Convert the dictionary to a two-dimensional list."""
    result_list = []
    for student_id, info in d.items():
        row = [student_id] + info
        result_list.append(row)
    return result_list
# e-convert2Dictionary


def convert2Dictionary(d):
    """Create a new dictionary with student name as key and average grade as value."""
    avg_dict = {}
    for info in d.values():
        name = info[0]
        grades = info[1:]
        average = sum(grades) / len(grades)
        avg_dict[name] = average
    return avg_dict


def main_problem_2():
    file_name = "students.txt"  # File containing the data

    # a-read2Dictionary
    student_dict = read2Dictionary(file_name)
    print("Student Dictionary:", student_dict)

    # b-findMin
    min_student_id, min_student_name = findMin(student_dict)
    print(
        f"Student with minimum average: ID={min_student_id}, Name={min_student_name}")

    # c-unqFirstName
    unique_first_names_count = unqFirstName(student_dict)
    print(
        f"Number of students with unique first names: {unique_first_names_count}")

    # d-convert2List
    student_list = convert2List(student_dict)
    print("Two-dimensional list:", student_list)

    # e-convert2Dictionary
    avg_dict = convert2Dictionary(student_dict)
    print("Average grades dictionary:", avg_dict)


if __name__ == "__main__":
    main_problem_2()