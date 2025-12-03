# 2.Method Overriding:-
class Principle:
    def emp(self):
        print("Principle is Employee of College")

    def emp_type(self):
        print("Principle is Full-Time Emp")

class Hod(Principle):
    def emp(self):
        print("Hod is Employee of College")

    def emp_type(self):
        print("Hod is Full-Time Emp")

all_data = Hod()
all_data.emp()
all_data.emp_type()
