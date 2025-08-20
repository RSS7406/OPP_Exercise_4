class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}
    
    def rate_lecture(self, lecturer, course, grade):
        if not isinstance(lecturer, Lecturer):
            return 'Ошибка: это не лектор'
        if course not in self.courses_in_progress:
            return 'Ошибка: студент не изучает этот курс'
        if course not in lecturer.courses_attached:
            return 'Ошибка: лектор не ведет этот курс'
        if not (0 <= grade <= 10):
            return 'Ошибка: оценка должна быть от 0 до 10'
        
        if course in lecturer.grades:
            lecturer.grades[course].append(grade)
        else:
            lecturer.grades[course] = [grade]
        return None

    def __str__(self):
        avg_grade = self.calculate_avg_grade()
        courses_in_progress = ', '.join(self.courses_in_progress) if self.courses_in_progress else 'Нет курсов'
        finished_courses = ', '.join(self.finished_courses) if self.finished_courses else 'Нет завершенных курсов'
        
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg_grade:.1f}\n"
                f"Курсы в процессе изучения: {courses_in_progress}\n"
                f"Завершенные курсы: {finished_courses}")
    
    def calculate_avg_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return sum(all_grades) / len(all_grades) if all_grades else 0
    
    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.calculate_avg_grade() < other.calculate_avg_grade()
    
    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.calculate_avg_grade() <= other.calculate_avg_grade()
    
    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.calculate_avg_grade() == other.calculate_avg_grade()
    
    def __ne__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.calculate_avg_grade() != other.calculate_avg_grade()
    
    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.calculate_avg_grade() > other.calculate_avg_grade()
    
    def __ge__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.calculate_avg_grade() >= other.calculate_avg_grade()

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []
    
    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}
    
    def __str__(self):
        avg_grade = self.calculate_avg_grade()
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {avg_grade:.1f}")
    
    def calculate_avg_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return sum(all_grades) / len(all_grades) if all_grades else 0
    
    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.calculate_avg_grade() < other.calculate_avg_grade()
    
    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.calculate_avg_grade() <= other.calculate_avg_grade()
    
    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.calculate_avg_grade() == other.calculate_avg_grade()
    
    def __ne__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.calculate_avg_grade() != other.calculate_avg_grade()
    
    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.calculate_avg_grade() > other.calculate_avg_grade()
    
    def __ge__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.calculate_avg_grade() >= other.calculate_avg_grade()

class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
    
    def rate_hw(self, student, course, grade):
        if not isinstance(student, Student):
            return 'Ошибка: это не студент'
        if course not in self.courses_attached:
            return 'Ошибка: Reviewer не прикреплен к этому курсу'
        if course not in student.courses_in_progress:
            return 'Ошибка: студент не изучает этот курс'
        if not (0 <= grade <= 10):
            return 'Ошибка: оценка должна быть от 0 до 10'
        
        if course in student.grades:
            student.grades[course].append(grade)
        else:
            student.grades[course] = [grade]
        return None

# Функции для подсчета средних оценок
def calculate_avg_hw_grade(students, course_name):
    """
    Подсчитывает среднюю оценку за домашние задания 
    по всем студентам для конкретного курса
    """
    total_grades = []
    for student in students:
        if course_name in student.grades:
            total_grades.extend(student.grades[course_name])
    
    if not total_grades:
        return 0
    return sum(total_grades) / len(total_grades)

def calculate_avg_lecture_grade(lecturers, course_name):
    """
    Подсчитывает среднюю оценку за лекции 
    по всем лекторам для конкретного курса
    """
    total_grades = []
    for lecturer in lecturers:
        if course_name in lecturer.grades:
            total_grades.extend(lecturer.grades[course_name])
    
    if not total_grades:
        return 0
    return sum(total_grades) / len(total_grades)

# ===== ПОЛЕВЫЕ ИСПЫТАНИЯ =====

print("=" * 50)
print("ПОЛЕВЫЕ ИСПЫТАНИЯ")
print("=" * 50)

# Создаем по 2 экземпляра каждого класса

# Студенты
student1 = Student('Ruoy', 'Eman', 'M')
student1.courses_in_progress = ['Python', 'Git', 'Java']
student1.finished_courses = ['Введение в программирование']

student2 = Student('Anna', 'Ivanova', 'F')
student2.courses_in_progress = ['Python', 'C++']
student2.finished_courses = ['Основы алгоритмов']

# Лекторы
lecturer1 = Lecturer('Ivan', 'Petrov')
lecturer1.courses_attached = ['Python', 'Java']

lecturer2 = Lecturer('Maria', 'Sidorova')
lecturer2.courses_attached = ['Python', 'C++', 'Git']

# Reviewers
reviewer1 = Reviewer('Petr', 'Vasiliev')
reviewer1.courses_attached = ['Python', 'Java']

reviewer2 = Reviewer('Olga', 'Kuznetsova')
reviewer2.courses_attached = ['C++', 'Git']

# Менторы
mentor1 = Mentor('Sergey', 'Popov')
mentor1.courses_attached = ['Python']

mentor2 = Mentor('Elena', 'Smirnova')
mentor2.courses_attached = ['Java']

# Выставляем оценки студентам
print("\n1. ВЫСТАВЛЯЕМ ОЦЕНКИ СТУДЕНТАМ:")
reviewer1.rate_hw(student1, 'Python', 9)
reviewer1.rate_hw(student1, 'Python', 10)
reviewer1.rate_hw(student1, 'Java', 8)
reviewer1.rate_hw(student2, 'Python', 7)

reviewer2.rate_hw(student1, 'Git', 9)
reviewer2.rate_hw(student2, 'C++', 10)

print("Оценки выставлены!")

# Выставляем оценки лекторам
print("\n2. ВЫСТАВЛЯЕМ ОЦЕНКИ ЛЕКТОРАМ:")
student1.rate_lecture(lecturer1, 'Python', 10)
student1.rate_lecture(lecturer1, 'Java', 9)
student2.rate_lecture(lecturer1, 'Python', 8)

student1.rate_lecture(lecturer2, 'Python', 9)
student1.rate_lecture(lecturer2, 'Git', 10)
student2.rate_lecture(lecturer2, 'C++', 8)

print("Оценки лекторам выставлены!")

# Выводим информацию о всех объектах
print("\n3. ИНФОРМАЦИЯ ОБ ОБЪЕКТАХ:")
print("\n--- СТУДЕНТ 1 ---")
print(student1)
print("\n--- СТУДЕНТ 2 ---")
print(student2)
print("\n--- ЛЕКТОР 1 ---")
print(lecturer1)
print("\n--- ЛЕКТОР 2 ---")
print(lecturer2)
print("\n--- REVIEWER 1 ---")
print(reviewer1)
print("\n--- REVIEWER 2 ---")
print(reviewer2)
print("\n--- MENTOR 1 ---")
print(mentor1)
print("\n--- MENTOR 2 ---")
print(mentor2)

# Тестируем сравнение
print("\n4. СРАВНЕНИЕ ОБЪЕКТОВ:")
print(f"Студент1 > Студент2: {student1 > student2}")
print(f"Лектор1 == Лектор2: {lecturer1 == lecturer2}")
print(f"Студент1 <= Студент2: {student1 <= student2}")

# Тестируем функции подсчета средних оценок
print("\n5. СРЕДНИЕ ОЦЕНКИ ПО КУРСАМ:")
students_list = [student1, student2]
lecturers_list = [lecturer1, lecturer2]

python_avg_hw = calculate_avg_hw_grade(students_list, 'Python')
python_avg_lecture = calculate_avg_lecture_grade(lecturers_list, 'Python')

java_avg_hw = calculate_avg_hw_grade(students_list, 'Java')
java_avg_lecture = calculate_avg_lecture_grade(lecturers_list, 'Java')

git_avg_hw = calculate_avg_hw_grade(students_list, 'Git')
git_avg_lecture = calculate_avg_lecture_grade(lecturers_list, 'Git')

print(f"Python - Средняя ДЗ: {python_avg_hw:.1f}, Средняя лекций: {python_avg_lecture:.1f}")
print(f"Java - Средняя ДЗ: {java_avg_hw:.1f}, Средняя лекций: {java_avg_lecture:.1f}")
print(f"Git - Средняя ДЗ: {git_avg_hw:.1f}, Средняя лекций: {git_avg_lecture:.1f}")

# Тестируем обработку ошибок
print("\n6. ТЕСТИРОВАНИЕ ОШИБОК:")
print("Попытка поставить оценку несуществующему курсу:")
result = reviewer1.rate_hw(student1, 'NonExistent', 5)
print(f"Результат: {result}")

print("Попытка студента оценить лектора по несуществующему курсу:")
result = student1.rate_lecture(lecturer1, 'NonExistent', 5)
print(f"Результат: {result}")

print("\n7. ФИНАЛЬНЫЕ ДАННЫЕ:")
print("Оценки студентов:")
for i, student in enumerate([student1, student2], 1):
    print(f"Студент {i}: {student.grades}")

print("\nОценки лекторов:")
for i, lecturer in enumerate([lecturer1, lecturer2], 1):
    print(f"Лектор {i}: {lecturer.grades}")