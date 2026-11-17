# 학생 리스트를 선언해주세요. 5명의 학생정보를 아래 속성으로 저장하세요
# 학생은 이름(name)
# 과목 점수 국어(korean),영어(english),수학(math),과학(science) 속성을 갖는다
students = [
    {"name":"철수", "korean": 60, "english":75, "math":75, "science":40},
    {"name":"영희", "korean": 67, "english":50, "math":100, "science":60},
    {"name":"미나", "korean": 76, "english":65, "math":87, "science":78},
    {"name":"조조", "korean": 98, "english":77, "math":60, "science":89},
    {"name":"장비", "korean": 80, "english":35, "math":20, "science":60}]

# 학생명단(성적표) 출력하세요
print("이름","총점","평균",sep="\t")
for student in students:
    # 점수의 총합과 평균을 구하세요
    score_sum = student["korean"]+student["english"]+student["math"]+student["science"]
    score_avg = score_sum / 4
    # 출력
    print(student["name"], score_sum, score_avg, sep="\t")




# class Student:
#     def __init__(self, name:str, korean:int =0, english:int=0, math:int=0, science:int=0):
#         self.name = name
#         self.korean = korean
#         self.english = english
#         self.math = math
#         self.science = science


