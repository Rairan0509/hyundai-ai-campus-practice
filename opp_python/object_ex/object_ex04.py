class Student:
    def __init__(self, name:str, korean:int =0, english:int=0, math:int=0, science:int=0):
        self.name = name
        self.korean = korean
        self.english = english
        self.math = math
        self.science = science

students = [Student("철수",60,75,75,40),Student("영희",67,50,100,60),Student("미나",76,65,87,78),Student("조조",98,77,60,89),Student("장비",80,35,20,60)]

students[0].name
students[0].korean




