class Salary:
    def __init__(self, base_pay, bonus, overtime):
        self.base_pay = base_pay
        self.bonus = bonus
        self.overtime = overtime

    # 총액
    def get_total(self):
        emp_total = self.base_pay + self.bonus + self.overtime
        return emp_total

    # 세금
    def get_tax(self):
        tax = self.get_total() * 0.1
        return tax

    # 실수령액
    def get_net(self):
        pay = self.get_total() - self.get_tax()
        return pay


class WorkHistory:
    def __init__(self, company, position, start_year, end_year):
        self.company = company          # 회사명
        self.position = position        # 직급
        self.start_year = start_year    # 입사연도
        self.end_year = end_year        # 퇴사연도

    def get_years(self):
        year = self.end_year - self.start_year
        return year

    def to_string(self):
        return "{}\t{}\t{}\t{}\t{}".format(
            self.company, self.position, self.start_year, self.end_year, self.get_years()
        )


class Employee:
    def __init__(self, name, salary, dept=""):
        self.name = name
        self.dept = dept
        self.salary = salary
        self.histories = []

    def add_history(self, history):
        self.histories.append(history)

    def get_career(self):
        total = 0
        for n in self.histories:
            total += n.get_years()
        return total

    def to_string(self):
            return "{}\t{}\t{}\t{}\t{}\t{}".format(self.name,
                                               self.dept, self.get_career(),
                                               self.salary.get_total(),
                                               self.salary.get_tax(),
                                               self.salary.get_net())


class Department:
    def __init__(self, name):
        self.name = name
        self.employees = []

    def add_employee(self, employees):
        self.employees.append(employees)

    def get_payroll(self):
        pay = 0
        for emp in self.employees:
            pay += emp.salary.get_total()
        return pay

    def get_avg_career(self):
        career = 0
        if len(self.employees) == 0:
            return 0
        for emp in self.employees:
            career += emp.get_career()
        avg_career = career / len(self.employees)
        return avg_career

    def print_members(self):
        for emp in self.employees:
            print(emp.to_string())


class Company:
    def __init__(self, name):
        self.name = name
        self.departments = []

    def add_department(self, departments):
        self.departments.append(departments)

    def get_employee_count(self):
        count = 0
        for department in self.departments:
            count += len(department.employees)
        return count
        
    def get_payroll(self):
        pay = 0
        for department in self.departments:
            pay += department.get_payroll()
        return pay
    
    def print_report(self):
        print("부서", "인원","급여 총액", "평균 경력",sep="\t")
        for department in self.departments:
            print("{}\t{}명\t{:.0f}\t{:.1f}년".format(department.name, len(department.employees), department.get_payroll(),department.get_avg_career()))
        print("{} 전체\t{}명\t{:.0f}".format(self.name, self.get_employee_count(), self.get_payroll()))


kimminsu = Employee("김민수", Salary(300, 50, 20), "개발팀")
choiseoyeon = Employee("최서연", Salary(350, 30, 25), "개발팀")
leejieun = Employee("이지은", Salary(320, 40, 30), "인사팀")
parkjunho = Employee("박준호", Salary(280, 60, 10), "영업팀")  # 신입
handoyun = Employee("한도윤", Salary(300, 70, 15), "마케팅팀")

kimminsu.add_history(WorkHistory("네오소프트", "사원", 2015, 2018))
kimminsu.add_history(WorkHistory("한빛시스템", "대리", 2018, 2022))
choiseoyeon.add_history(WorkHistory("데이터랩", "연구원", 2012, 2016))
choiseoyeon.add_history(WorkHistory("클라우드원", "선임", 2016, 2020))
choiseoyeon.add_history(WorkHistory("넥스트AI", "책임", 2020, 2023))
leejieun.add_history(WorkHistory("그린HR", "사원", 2017, 2021))
handoyun.add_history(WorkHistory("브랜드웍스", "사원", 2019, 2022))

dev = Department("개발팀")
dev.add_employee(kimminsu)
dev.add_employee(choiseoyeon)
hr = Department("인사팀")
hr.add_employee(leejieun)
sales = Department("영업팀")
sales.add_employee(parkjunho)
marketing = Department("마케팅팀")
marketing.add_employee(handoyun)

bluewave = Company("블루웨이브")
bluewave.add_department(dev)
bluewave.add_department(hr)
bluewave.add_department(sales)
bluewave.add_department(marketing)

bluewave.print_report()


