def create_student(name:str, korean:int, english:int, math:int, science:int):
    return {
        "name":name,
        "korean":korean,
        "english":english,
        "math":math,
        "science":science,
    }

students = [
    create_student("철수",60,75,75,40),
    create_student("영희",67,50,100,60),
    create_student("미나",76,65,87,78),
    create_student("조조",98,77,60,89),
    create_student("장비",80,35,20,60),
    ]

print("이름","총점","평균",sep="\t")
for student in students:
    # 점수의 총합과 평균을 구하세요
    score_sum = student["korean"]+student["english"]+student["math"]+student["science"]
    score_avg = score_sum / 4
    # 출력
    print(student["name"], score_sum, score_avg, sep="\t")
print()



# 학생을 처리하는 함수 3개를 구현하세요
# 학생 총점을 리턴하는 함수 : student_get_sum(student)
def student_get_sum(student):
    score_sum = student["korean"]+student["english"]+student["math"]+student["science"]
    return score_sum
# 학생 평균을 리턴하는 함수 : student_get_avg(student)
def student_get_avg(student):
    score_avg = student_get_sum(student) / 4
    return score_avg
# 학생 한명의 점수를 출력하는 함수 : student_to_string(student)
def student_to_string(student):
    return "{}\t{}\t{}".format(student["name"], student_get_sum(student), student_get_avg(student))

# 학생명단(출석표) 출력하세요
print("이름","총점","평균",sep="\t")
for student in students:
    print(student_to_string(student))

