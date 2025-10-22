#this is based on the other income formate
print("Employee Salary Calculator")

class employee_details():
    def name(self):
        emp_name=input("Enter a Emplyee Name: ")
        Des_name=input("Enter Employee Designation: ")
        Depart_name=input("Enter Employee Department: ")
        salary=float(input("Enter Employee salary: "))
        if salary>1000 and salary<=3000:
            print(salary*0.25)
        elif salary>1000 and salary<=3000:
            print(75)
        elif salary<=1000 and salary>1000:
            print(0)
        elif salary<3000 and salary>3000:
            print(60)
        else:
            HRA=salary*0.20
            DA=salary*0.30
            CA=100
            EA=100
            PF=salary*0.6
            GIP=80
            print(f"The Employee {emp_name} House Rent Allowance is",HRA)
            print(f"The Employee {emp_name} Dearness Allowance is",DA)
            print(f"The Employee {emp_name} Conveyance Allowance is",CA)
            print(f"The Employee {emp_name} Entertainment Allowance is",EA)
            print(f"The Employee {emp_name} Provident Fund is",PF)
            print(f"The Employee {emp_name} GIP is",GIP)
        Deducation=PF+GIP
        print(f"Employee {emp_name} deduction amount is",Deducation)
        Gross_salary=salary+HRA+DA+CA+EA
        print(f"Employee {emp_name} Gross salary is",Gross_salary)
        Net_salary=Gross_salary-Deducation
        print(f"Employee {emp_name} Net Salary is",Net_salary)
        

# a=employee_details()
# print(a.name())
employee_details().name()

#Employee Details Which We know as in argument
print("Employee Salary Calculator")
class employee_details():
    def __init__(self,Emp_id,Name,Basic_Salary):
        self.Emp_id=Emp_id
        self.Name=Name
        self.Basic_Salary=Basic_Salary
    def cal_pf(self):
        return self.Basic_Salary*0.12
    def cal_esi(self):
        return self.Basic_Salary*0.075
    def cal_hra(self):
        return self.Basic_Salary*0.40
    def cal_da(self):
        return self.Basic_Salary*0.10
    def cal_gross_salary(self):
        return self.Basic_Salary+self.cal_hra()+self.cal_da()
    def cal_net_salary(self):
        pf=self.cal_pf()
        esi=self.cal_esi()
        gross_salary=self.cal_gross_salary()
        net_salary=gross_salary-pf-esi
        return net_salary

    def display_all(self):
        print(f"Employee ID: {self.Emp_id}")
        print(f"Employee Name : {self.Name}")
        print(f"Employee Basic Salary : {self.Basic_Salary}")
        print(f"Employee PF(Provident Fund): {self.cal_pf()}")
        print(f"Employee ESI(Employee State Insurance): {self.cal_esi()}")
        print(f"Employee HRA(House Rent Allowance): {self.cal_hra()}")
        print(f"Employee DA(Dearness Allowance): {self.cal_da()}")
        print(f"Employee Gross Salary: {self.cal_gross_salary()}")
        print(f"Employee Net Salary: {self.cal_net_salary()}")

employee_details(Emp_id="Emp-1001",Name="Hemlata",Basic_Salary=25000).display_all()

#With user Input Employee Details
print("Employee Salary Calculator")
class employee_details():
    def Deatils(self):
        Emp_id=int(input("Enter Employee ID: Emp-"))
        Name=input("Enter Employee Name:")
        Basic_salary=float(input("Enter Employee Basic_salary:"))
    
        PF=Basic_salary*0.12
        ESI=Basic_salary*0.075
        HRA=Basic_salary*0.40
        DA=Basic_salary*0.10
        Gross_Salary=Basic_salary+HRA+DA
        Net_Salary=Gross_Salary-PF-ESI

        print(f"Employee PF(Provident Fund): {PF}")
        print(f"Employee ESI(Employee State Insurance): {ESI}")
        print(f"Employee HRA(House Rent Allowance): {HRA}")
        print(f"Employee DA(Dearness Allowance): {DA}")
        print(f"Employee Gross Salary: {Gross_Salary}")
        print(f"Employee Net Salary: {Net_Salary}")

employee_details().Deatils()