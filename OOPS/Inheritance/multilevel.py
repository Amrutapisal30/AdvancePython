class Company:
    def __init__(self,com_name,loc):
        self.com_name=com_name
        self.loc=loc

class Manger(Company):
    def __init__(self, com_name, loc,man_name,dept):
        super().__init__(com_name, loc)
        self.man_name=man_name
        self.dept=dept

class Worker(Manger):
    def __init__(self, com_name, loc, man_name, dept,w_name,sal):
        super().__init__(com_name, loc, man_name, dept)
        self.w_name=w_name
        self.sal=sal

    def display(self):
        print(f"""comapny name:{self.com_name} loc:{self.loc} Mangaer name:{self.man_name}
             dept:{self.dept} worker name:{self.w_name} salary:{self.sal}""")
        
w=Worker("wipro","pune","john","IT","yash",45000)
w.display()
