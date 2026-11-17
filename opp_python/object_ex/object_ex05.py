class Student:
    def __init__(self, name:str, korean:int =0, english:int=0, math:int=0, science:int=0):
        self.name = name
        self.korean = korean
        self.english = english
        self.math = math
        self.science = science

    def get_sum(self):
        score_sum = self.korean+self.english+ self.math+self.science
        return score_sum

    def get_avg(self):
        score_avg = self.get_sum() / 4
        return score_avg

    def to_string(self):
        return "{}\t{}\t{}".format(self.name, self.get_sum(), self.get_avg())


students = [Student("철수",60,75,75,40),Student("영희",67,50,100,60),Student("미나",76,65,87,78),Student("조조",98,77,60,89),Student("장비",80,35,20,60)]

# 학생명단(성적표) 출력하세요
print("이름","총점","평균",sep="\t")
for student in students:
    print(student.to_string())