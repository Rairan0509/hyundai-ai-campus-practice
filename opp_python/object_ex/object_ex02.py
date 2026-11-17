# 딕셔너리를 리턴하는 함수를 선언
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







        