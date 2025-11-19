grades={
    'A': (70,100),
    'B': (60,69),
    'C': (50,59),
    'F': (0,50)
}


average = {}

for grade, scores_tuple in grades.items():
    total_score = sum(scores_tuple)
    num_scores = len(scores_tuple)
    avg = total_score / num_scores
    average[grade] = avg



print('Average scores for each student:')
for grade, avg in average.items():
    print(f"Grades {grade}: {avg}")

print("\n")

score=[]
firstScore = input('Enter first Score: ')
secondScore = input ('Enter second score: ')
thirdScore = input('Enter third score: ')
fourthScore = input('Enter forth score: ')

score.extend([float(firstScore), float(secondScore), float(thirdScore),float(fourthScore)])
print(score)

finalScore = {}

for (grade, scores_tuple), extra in zip(grades.items(), score):
    final = average [grade]+ extra /100
    finalScore[grade] = final

print("\n")

print("Final combined scores: ")
for grade, value in finalScore.items():
    print(f"{grade}:{value}")


highest_grade = max(finalScore, key=finalScore.get)
highest_score = finalScore[highest_grade]
lowest_grade = min(finalScore, key=finalScore.get)
lowest_score = finalScore[lowest_grade]

print("\n Highest Score: ")
print(f"{highest_grade} with {highest_score}")
print("\nLowest Score: ")
print(f"{lowest_grade} with {lowest_score}")