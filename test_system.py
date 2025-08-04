#!/usr/bin/env python3
"""
Test script to demonstrate the Course Registration System functionality
This script shows how the system works without requiring user interaction
"""

import json
from course_registration_system import Course, Student, Admin, CourseManager

def test_system():
    """Test the system functionality"""
    print("="*60)
    print("COURSE REGISTRATION SYSTEM - DEMONSTRATION")
    print("="*60)
    
    # Create a course manager
    manager = CourseManager()
    
    # Test 1: Display all courses
    print("\n1. DISPLAYING ALL COURSES:")
    print("-" * 40)
    for course in manager.courses.values():
        print(f"Course: {course.course_id} - {course.name}")
        print(f"Instructor: {course.instructor}")
        print(f"Credits: {course.credits}, Capacity: {course.get_availability_info()}")
        print(f"Description: {course.description}")
        print()
    
    # Test 2: Display all students
    print("\n2. DISPLAYING ALL STUDENTS:")
    print("-" * 40)
    for student in manager.students.values():
        print(f"Student: {student.student_id} - {student.name}")
        print(f"Email: {student.email}, Major: {student.major}")
        print(f"Registered Courses: {len(student.registered_courses)}")
        print()
    
    # Test 3: Register a student for a course
    print("\n3. REGISTERING STUDENT FOR COURSE:")
    print("-" * 40)
    student_id = "S001"
    course_id = "CS101"
    
    if manager.register_student_for_course(student_id, course_id):
        print(f"Successfully registered {student_id} for {course_id}")
    else:
        print(f"Failed to register {student_id} for {course_id}")
    
    # Test 4: Show student's courses after registration
    print("\n4. STUDENT'S COURSES AFTER REGISTRATION:")
    print("-" * 40)
    student_courses = manager.get_student_courses(student_id)
    for course in student_courses:
        print(f"Registered: {course.course_id} - {course.name}")
    
    # Test 5: Show course enrollment after registration
    print("\n5. COURSE ENROLLMENT AFTER REGISTRATION:")
    print("-" * 40)
    course = manager.courses[course_id]
    print(f"Course: {course.course_id} - {course.name}")
    print(f"Enrollment: {course.get_availability_info()}")
    print(f"Enrolled Students: {course.enrolled_students}")
    
    # Test 6: Search functionality
    print("\n6. SEARCH FUNCTIONALITY:")
    print("-" * 40)
    search_results = manager.search_courses("computer")
    print(f"Search results for 'computer': {len(search_results)} courses found")
    for course in search_results:
        print(f"  - {course.course_id}: {course.name}")
    
    # Test 7: Admin functionality - Add a new course
    print("\n7. ADMIN FUNCTIONALITY - ADDING NEW COURSE:")
    print("-" * 40)
    admin = manager.admins["A001"]
    new_course_id = "CS201"
    
    if admin.add_course(manager, new_course_id, "Advanced Programming", 
                       "Dr. Brown", 4, 25, "Advanced programming concepts"):
        print(f"Successfully added course: {new_course_id}")
    else:
        print(f"Failed to add course: {new_course_id}")
    
    # Test 8: Show updated course list
    print("\n8. UPDATED COURSE LIST:")
    print("-" * 40)
    for course in manager.courses.values():
        print(f"Course: {course.course_id} - {course.name} ({course.get_availability_info()})")
    
    # Test 9: Data persistence test
    print("\n9. DATA PERSISTENCE TEST:")
    print("-" * 40)
    manager.save_data()
    print("Data saved to registration_data.json")
    
    # Test 10: Load data test
    print("\n10. LOADING DATA TEST:")
    print("-" * 40)
    new_manager = CourseManager()
    print(f"Loaded {len(new_manager.courses)} courses")
    print(f"Loaded {len(new_manager.students)} students")
    print(f"Loaded {len(new_manager.admins)} admins")
    
    print("\n" + "="*60)
    print("DEMONSTRATION COMPLETED SUCCESSFULLY!")
    print("="*60)
    print("\nTo run the interactive system, use: python course_registration_system.py")
    print("Sample login credentials:")
    print("  Students: S001, S002, S003")
    print("  Admin: A001")

if __name__ == "__main__":
    test_system() 