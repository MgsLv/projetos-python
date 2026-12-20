student = input('What is the name of the student?')
grade1 = float(input('Type the first grade:'))
grade2 = float(input('Type the second grade:'))
grade3 = float(input('Type the third grade:'))
media = (grade1 + grade2 + grade3) / 3

print(f'The average grade of {student} is: {media:.1f}')
