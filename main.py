# practical 1
from base_task import AcademicTask
from student import StudentProfile
from portal import CoursePortal

if __name__ == "__main__":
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
