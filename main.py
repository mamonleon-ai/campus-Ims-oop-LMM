<<<<<<< HEAD
#Practical 1 

from base_task import AcademicTask
from student import StudentProfile
from portal import CoursePortal

if _name_ == "_main_":
    print("--- Course Portal ---")
    portal = CoursePortal("Legendary 101")
    portal.accept_submission("Telemachus")

    print("\n--- Student Profile ---")
    student = StudentProfile("Telemachus", "MLM505")
    student.add_points(20)
    print(f"Student Name: {student.student_name}")
    print(f"Current Score: {student.get_current_score()}")

    print("\n--- Portal Lockdown ---")
    portal.lock_portal()
    portal.accept_submission("Telemachus")
=======
from student import StudentProfile
from portal import CoursePortal
from quiz_task import Quiz
from essay_task import Essay
from auto_grader import BatchGrader

if _name_ == "_main_":
    print("=== Finals Week Simulation ===")

    student = StudentProfile("Alex Smith", "S99821")
    portal = CoursePortal("Object-Oriented Programming")

    portal.accept_submission(student.student_name)

    quiz1 = Quiz("Python Basics Quiz", max_points=20, total_questions=10)
    quiz1.submit_work(9)

    quiz2 = Quiz("OOP Principles Quiz", max_points=30, total_questions=15)
    quiz2.submit_work(12)

    essay1 = Essay("Inheritance Essay", max_points=50, minimum_words=200)
    essay1.submit_work(250)

    essay2 = Essay("Polymorphism Essay", max_points=50, minimum_words=300)
    essay2.submit_work(180)  # Falls short of minimum word count

    mixed_tasks = [quiz1, quiz2, essay1, essay2]

    print("\n=== Processing Grades via BatchGrader ===")
    grader = BatchGrader()
    grader.process_grades(mixed_tasks, student)

    print(f"\nFinal Total Score for {student.student_name}: {student.get_current_score()} points")
>>>>>>> feature/portal


