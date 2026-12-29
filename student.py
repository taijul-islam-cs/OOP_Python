class StudentDatabase:
    student_list=[]
    @classmethod
    def add_student(cls,student):
        cls.student_list.append(student)

    @classmethod
    def find_student(cls,student_id):
        for student in cls.student_list:
            if student.get_student_id()==student_id:
                return student
        return None
class Student:
    def __init__(self, student_id,name,department,is_enrolled=False):
        self.__student_id =student_id
        self.__name =name
        self.__department=department
        self.__is_enrolled =is_enrolled
        StudentDatabase.add_student(self)

    def get_student_id(self):
        return self.__student_id
    def enroll_student(self):
        if self.__is_enrolled:
            print(self.__name,"is already enrolled.")
        else:
            self.__is_enrolled=True
            print(self.__name,"has been enrolled.")
    def drop_student(self):
        if not self.__is_enrolled:
            print(self.__name,"is not enrolled, so cannot drop.")
        else:
            self.__is_enrolled = False
            print(self.__name, "has been dropped.")

    def view_student_info(self):
        if self.__is_enrolled:
            status = "Enrolled"
        else:
            status = "Not Enrolled"
        print("ID:", self.__student_id, "| Name:", self.__name,
              "| Dept:", self.__department, "| Status:", status)


# students
Student("101","Rahim Uddin","CSE",True)
Student("102","Karima Akter","EEE")
Student("103","Sakib Hasan","BBA",True)
while True:
    print("\n Student Management System ")
    print("1. View All Students")
    print("2. Enroll Student")
    print("3. Drop Student")
    print("4. Exit")
    try:
        choice = input("Enter your choice: ").strip()
    except EOFError:
        print("\nNo more input available. Exiting program.")
        break
    if choice == "1":
        if len(StudentDatabase.student_list)==0:
            print("No students found.")
        for student in StudentDatabase.student_list:
            student.view_student_info()
    elif choice =="2" or choice=="3":
        try:
            student_id =input("Enter student ID: ").strip()
        except EOFError:
            print("\nNo more input available. Exiting program.")
            break
        student=StudentDatabase.find_student(student_id)

        if student is None:
            print("Invalid student ID.")
        elif choice=="2":
            student.enroll_student()
        else:
            student.drop_student()

    elif choice=="4":
        print("Exiting program. Goodbye!")
        break
    else:
        print("Invalid choice, please enter 1 to 4.")
