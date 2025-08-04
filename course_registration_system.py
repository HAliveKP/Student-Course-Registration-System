import os
import json
from datetime import datetime
from typing import List, Dict, Optional

class Course:
    """Class to represent a course in the system"""
    
    def __init__(self, course_id: str, name: str, instructor: str, credits: int, 
                 max_capacity: int, description: str = ""):
        self.course_id = course_id
        self.name = name
        self.instructor = instructor
        self.credits = credits
        self.max_capacity = max_capacity
        self.current_enrollment = 0
        self.description = description
        self.enrolled_students = []
    
    def add_student(self, student_id: str) -> bool:
        """Add a student to the course if capacity allows"""
        if self.current_enrollment < self.max_capacity and student_id not in self.enrolled_students:
            self.enrolled_students.append(student_id)
            self.current_enrollment += 1
            return True
        return False
    
    def remove_student(self, student_id: str) -> bool:
        """Remove a student from the course"""
        if student_id in self.enrolled_students:
            self.enrolled_students.remove(student_id)
            self.current_enrollment -= 1
            return True
        return False
    
    def is_available(self) -> bool:
        """Check if course has available spots"""
        return self.current_enrollment < self.max_capacity
    
    def get_availability_info(self) -> str:
        """Get formatted availability information"""
        return f"{self.current_enrollment}/{self.max_capacity} students enrolled"
    
    def to_dict(self) -> Dict:
        """Convert course to dictionary for storage"""
        return {
            'course_id': self.course_id,
            'name': self.name,
            'instructor': self.instructor,
            'credits': self.credits,
            'max_capacity': self.max_capacity,
            'current_enrollment': self.current_enrollment,
            'description': self.description,
            'enrolled_students': self.enrolled_students
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Course':
        """Create course from dictionary"""
        course = cls(
            data['course_id'],
            data['name'],
            data['instructor'],
            data['credits'],
            data['max_capacity'],
            data.get('description', '')
        )
        course.current_enrollment = data['current_enrollment']
        course.enrolled_students = data['enrolled_students']
        return course

class Student:
    """Class to represent a student in the system"""
    
    def __init__(self, student_id: str, name: str, email: str, major: str = ""):
        self.student_id = student_id
        self.name = name
        self.email = email
        self.major = major
        self.registered_courses = []
        self.gpa = 0.0
    
    def register_course(self, course_id: str) -> bool:
        """Register for a course"""
        if course_id not in self.registered_courses:
            self.registered_courses.append(course_id)
            return True
        return False
    
    def drop_course(self, course_id: str) -> bool:
        """Drop a course"""
        if course_id in self.registered_courses:
            self.registered_courses.remove(course_id)
            return True
        return False
    
    def get_course_count(self) -> int:
        """Get number of registered courses"""
        return len(self.registered_courses)
    
    def update_profile(self, name: str = None, email: str = None, major: str = None):
        """Update student profile information"""
        if name:
            self.name = name
        if email:
            self.email = email
        if major:
            self.major = major
    
    def to_dict(self) -> Dict:
        """Convert student to dictionary for storage"""
        return {
            'student_id': self.student_id,
            'name': self.name,
            'email': self.email,
            'major': self.major,
            'registered_courses': self.registered_courses,
            'gpa': self.gpa
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Student':
        """Create student from dictionary"""
        student = cls(
            data['student_id'],
            data['name'],
            data['email'],
            data.get('major', '')
        )
        student.registered_courses = data['registered_courses']
        student.gpa = data.get('gpa', 0.0)
        return student

class Admin:
    """Class to represent an admin in the system"""
    
    def __init__(self, admin_id: str, name: str, email: str):
        self.admin_id = admin_id
        self.name = name
        self.email = email
    
    def add_course(self, course_manager, course_id: str, name: str, instructor: str, 
                   credits: int, max_capacity: int, description: str = "") -> bool:
        """Add a new course to the system"""
        if course_id not in course_manager.courses:
            new_course = Course(course_id, name, instructor, credits, max_capacity, description)
            course_manager.courses[course_id] = new_course
            return True
        return False
    
    def remove_course(self, course_manager, course_id: str) -> bool:
        """Remove a course from the system"""
        if course_id in course_manager.courses:
            # Remove course from all students' registrations
            for student in course_manager.students.values():
                student.drop_course(course_id)
            del course_manager.courses[course_id]
            return True
        return False
    
    def edit_course(self, course_manager, course_id: str, **kwargs) -> bool:
        """Edit course details"""
        if course_id in course_manager.courses:
            course = course_manager.courses[course_id]
            for key, value in kwargs.items():
                if hasattr(course, key) and key not in ['course_id', 'current_enrollment', 'enrolled_students']:
                    setattr(course, key, value)
            return True
        return False 

class CourseManager:
    """Main class to manage the course registration system"""
    
    def __init__(self):
        self.courses = {}
        self.students = {}
        self.admins = {}
        self.current_user = None
        self.current_user_type = None
        self.data_file = "registration_data.json"
        self.load_data()
    
    def load_data(self):
        """Load data from file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                
                # Load courses
                for course_data in data.get('courses', []):
                    course = Course.from_dict(course_data)
                    self.courses[course.course_id] = course
                
                # Load students
                for student_data in data.get('students', []):
                    student = Student.from_dict(student_data)
                    self.students[student.student_id] = student
                
                # Load admins
                for admin_data in data.get('admins', []):
                    admin = Admin(admin_data['admin_id'], admin_data['name'], admin_data['email'])
                    self.admins[admin.admin_id] = admin
                    
            except Exception as e:
                print(f"Error loading data: {e}")
                self.initialize_sample_data()
        else:
            self.initialize_sample_data()
    
    def save_data(self):
        """Save data to file"""
        data = {
            'courses': [course.to_dict() for course in self.courses.values()],
            'students': [student.to_dict() for student in self.students.values()],
            'admins': [{'admin_id': admin.admin_id, 'name': admin.name, 'email': admin.email} 
                      for admin in self.admins.values()]
        }
        
        try:
            with open(self.data_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error saving data: {e}")
    
    def initialize_sample_data(self):
        """Initialize system with sample data"""
        # Add sample courses
        sample_courses = [
            Course("CS101", "Introduction to Computer Science", "Dr. Smith", 3, 30, 
                   "Basic programming concepts and problem solving"),
            Course("MATH201", "Calculus I", "Dr. Johnson", 4, 25, 
                   "Differential calculus and applications"),
            Course("ENG101", "English Composition", "Prof. Davis", 3, 35, 
                   "Academic writing and critical thinking"),
            Course("PHYS101", "Physics I", "Dr. Wilson", 4, 20, 
                   "Mechanics, thermodynamics, and waves"),
            Course("HIST101", "World History", "Prof. Brown", 3, 40, 
                   "Survey of world civilizations")
        ]
        
        for course in sample_courses:
            self.courses[course.course_id] = course
        
        # Add sample students
        sample_students = [
            Student("S001", "Alice Johnson", "alice@university.edu", "Computer Science"),
            Student("S002", "Bob Smith", "bob@university.edu", "Mathematics"),
            Student("S003", "Carol Davis", "carol@university.edu", "Physics")
        ]
        
        for student in sample_students:
            self.students[student.student_id] = student
        
        # Add sample admin
        admin = Admin("A001", "Admin User", "admin@university.edu")
        self.admins[admin.admin_id] = admin
    
    def authenticate_user(self, user_id: str, user_type: str) -> bool:
        """Authenticate user login"""
        if user_type == "student" and user_id in self.students:
            self.current_user = self.students[user_id]
            self.current_user_type = "student"
            return True
        elif user_type == "admin" and user_id in self.admins:
            self.current_user = self.admins[user_id]
            self.current_user_type = "admin"
            return True
        return False
    
    def logout(self):
        """Logout current user"""
        self.current_user = None
        self.current_user_type = None
    
    def view_available_courses(self) -> List[Course]:
        """Get list of available courses"""
        return [course for course in self.courses.values() if course.is_available()]
    
    def search_courses(self, keyword: str) -> List[Course]:
        """Search courses by keyword"""
        keyword = keyword.lower()
        results = []
        for course in self.courses.values():
            if (keyword in course.name.lower() or 
                keyword in course.instructor.lower() or 
                keyword in course.description.lower() or
                keyword in course.course_id.lower()):
                results.append(course)
        return results
    
    def register_student_for_course(self, student_id: str, course_id: str) -> bool:
        """Register a student for a course"""
        if (student_id in self.students and 
            course_id in self.courses and
            self.courses[course_id].add_student(student_id)):
            self.students[student_id].register_course(course_id)
            return True
        return False
    
    def drop_student_from_course(self, student_id: str, course_id: str) -> bool:
        """Drop a student from a course"""
        if (student_id in self.students and 
            course_id in self.courses and
            self.courses[course_id].remove_student(student_id)):
            self.students[student_id].drop_course(course_id)
            return True
        return False
    
    def get_student_courses(self, student_id: str) -> List[Course]:
        """Get courses registered by a student"""
        if student_id in self.students:
            student = self.students[student_id]
            return [self.courses[course_id] for course_id in student.registered_courses 
                    if course_id in self.courses]
        return [] 

class RegistrationSystem:
    """Main interface class for the registration system"""
    
    def __init__(self):
        self.manager = CourseManager()
    
    def display_welcome(self):
        """Display welcome message"""
        print("\n" + "="*60)
        print("    WELCOME TO THE COURSE REGISTRATION SYSTEM")
        print("="*60)
        print(f"Current time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*60)
    
    def display_login_menu(self):
        """Display login menu"""
        print("\nPlease select user type:")
        print("1. Student Login")
        print("2. Admin Login")
        print("3. Exit")
    
    def get_user_input(self, prompt: str) -> str:
        """Get user input with validation"""
        while True:
            user_input = input(prompt).strip()
            if user_input:
                return user_input
            print("Input cannot be empty. Please try again.")
    
    def student_login(self) -> bool:
        """Handle student login"""
        print("\n--- Student Login ---")
        student_id = self.get_user_input("Enter Student ID: ")
        
        if self.manager.authenticate_user(student_id, "student"):
            print(f"\nWelcome, {self.manager.current_user.name}!")
            return True
        else:
            print("Invalid Student ID. Please try again.")
            return False
    
    def admin_login(self) -> bool:
        """Handle admin login"""
        print("\n--- Admin Login ---")
        admin_id = self.get_user_input("Enter Admin ID: ")
        
        if self.manager.authenticate_user(admin_id, "admin"):
            print(f"\nWelcome, {self.manager.current_user.name}!")
            return True
        else:
            print("Invalid Admin ID. Please try again.")
            return False
    
    def display_student_menu(self):
        """Display student menu"""
        print("\n" + "-"*50)
        print("STUDENT MENU")
        print("-"*50)
        print("1. View Available Courses")
        print("2. Register for a Course")
        print("3. View My Courses")
        print("4. Drop a Course")
        print("5. Edit My Profile")
        print("6. Search Courses")
        print("7. Logout")
        print("-"*50)
    
    def display_admin_menu(self):
        """Display admin menu"""
        print("\n" + "-"*50)
        print("ADMIN MENU")
        print("-"*50)
        print("1. Add New Course")
        print("2. Remove Existing Course")
        print("3. View All Courses & Enrollments")
        print("4. Edit Course Details")
        print("5. View All Students")
        print("6. Logout")
        print("-"*50)
    
    def handle_student_view_courses(self):
        """Handle viewing available courses"""
        print("\n--- Available Courses ---")
        available_courses = self.manager.view_available_courses()
        
        if not available_courses:
            print("No courses available for registration.")
            return
        
        print(f"{'ID':<8} {'Name':<25} {'Instructor':<15} {'Credits':<8} {'Availability':<15}")
        print("-" * 80)
        
        for course in available_courses:
            print(f"{course.course_id:<8} {course.name:<25} {course.instructor:<15} "
                  f"{course.credits:<8} {course.get_availability_info():<15}")
    
    def handle_student_register_course(self):
        """Handle course registration"""
        print("\n--- Register for a Course ---")
        
        # Show available courses
        available_courses = self.manager.view_available_courses()
        if not available_courses:
            print("No courses available for registration.")
            return
        
        print("Available courses:")
        for i, course in enumerate(available_courses, 1):
            print(f"{i}. {course.course_id} - {course.name} ({course.get_availability_info()})")
        
        try:
            choice = int(self.get_user_input("\nEnter course number to register: "))
            if 1 <= choice <= len(available_courses):
                selected_course = available_courses[choice - 1]
                
                if self.manager.register_student_for_course(
                    self.manager.current_user.student_id, selected_course.course_id):
                    print(f"Successfully registered for {selected_course.name}!")
                else:
                    print("Registration failed. Course might be full or you're already registered.")
            else:
                print("Invalid choice.")
        except ValueError:
            print("Please enter a valid number.")
    
    def handle_student_view_my_courses(self):
        """Handle viewing student's registered courses"""
        print("\n--- My Registered Courses ---")
        student_courses = self.manager.get_student_courses(self.manager.current_user.student_id)
        
        if not student_courses:
            print("You are not registered for any courses.")
            return
        
        print(f"{'ID':<8} {'Name':<25} {'Instructor':<15} {'Credits':<8}")
        print("-" * 60)
        
        for course in student_courses:
            print(f"{course.course_id:<8} {course.name:<25} {course.instructor:<15} {course.credits:<8}")
        
        print(f"\nTotal courses: {len(student_courses)}")
    
    def handle_student_drop_course(self):
        """Handle dropping a course"""
        print("\n--- Drop a Course ---")
        student_courses = self.manager.get_student_courses(self.manager.current_user.student_id)
        
        if not student_courses:
            print("You are not registered for any courses.")
            return
        
        print("Your registered courses:")
        for i, course in enumerate(student_courses, 1):
            print(f"{i}. {course.course_id} - {course.name}")
        
        try:
            choice = int(self.get_user_input("\nEnter course number to drop: "))
            if 1 <= choice <= len(student_courses):
                selected_course = student_courses[choice - 1]
                
                if self.manager.drop_student_from_course(
                    self.manager.current_user.student_id, selected_course.course_id):
                    print(f"Successfully dropped {selected_course.name}!")
                else:
                    print("Failed to drop course.")
            else:
                print("Invalid choice.")
        except ValueError:
            print("Please enter a valid number.")
    
    def handle_student_edit_profile(self):
        """Handle editing student profile"""
        print("\n--- Edit Profile ---")
        student = self.manager.current_user
        
        print(f"Current profile:")
        print(f"Name: {student.name}")
        print(f"Email: {student.email}")
        print(f"Major: {student.major}")
        
        print("\nEnter new information (press Enter to keep current value):")
        
        new_name = input(f"New name ({student.name}): ").strip()
        new_email = input(f"New email ({student.email}): ").strip()
        new_major = input(f"New major ({student.major}): ").strip()
        
        student.update_profile(
            name=new_name if new_name else None,
            email=new_email if new_email else None,
            major=new_major if new_major else None
        )
        
        print("Profile updated successfully!")
    
    def handle_student_search_courses(self):
        """Handle course search"""
        print("\n--- Search Courses ---")
        keyword = self.get_user_input("Enter search keyword: ")
        
        results = self.manager.search_courses(keyword)
        
        if not results:
            print("No courses found matching your search.")
            return
        
        print(f"\nFound {len(results)} course(s):")
        print(f"{'ID':<8} {'Name':<25} {'Instructor':<15} {'Credits':<8} {'Availability':<15}")
        print("-" * 80)
        
        for course in results:
            availability = "Available" if course.is_available() else "Full"
            print(f"{course.course_id:<8} {course.name:<25} {course.instructor:<15} "
                  f"{course.credits:<8} {availability:<15}")
    
    def handle_admin_add_course(self):
        """Handle adding a new course"""
        print("\n--- Add New Course ---")
        
        course_id = self.get_user_input("Course ID: ")
        if course_id in self.manager.courses:
            print("Course ID already exists.")
            return
        
        name = self.get_user_input("Course Name: ")
        instructor = self.get_user_input("Instructor: ")
        
        try:
            credits = int(self.get_user_input("Credits: "))
            max_capacity = int(self.get_user_input("Maximum Capacity: "))
        except ValueError:
            print("Credits and capacity must be numbers.")
            return
        
        description = input("Description (optional): ").strip()
        
        if self.manager.current_user.add_course(
            self.manager, course_id, name, instructor, credits, max_capacity, description):
            print("Course added successfully!")
        else:
            print("Failed to add course.")
    
    def handle_admin_remove_course(self):
        """Handle removing a course"""
        print("\n--- Remove Course ---")
        
        if not self.manager.courses:
            print("No courses available to remove.")
            return
        
        print("Available courses:")
        for i, course in enumerate(self.manager.courses.values(), 1):
            print(f"{i}. {course.course_id} - {course.name}")
        
        try:
            choice = int(self.get_user_input("\nEnter course number to remove: "))
            course_list = list(self.manager.courses.values())
            if 1 <= choice <= len(course_list):
                selected_course = course_list[choice - 1]
                
                confirm = input(f"Are you sure you want to remove {selected_course.name}? (y/n): ").lower()
                if confirm == 'y':
                    if self.manager.current_user.remove_course(self.manager, selected_course.course_id):
                        print("Course removed successfully!")
                    else:
                        print("Failed to remove course.")
                else:
                    print("Operation cancelled.")
            else:
                print("Invalid choice.")
        except ValueError:
            print("Please enter a valid number.")
    
    def handle_admin_view_courses(self):
        """Handle viewing all courses and enrollments"""
        print("\n--- All Courses & Enrollments ---")
        
        if not self.manager.courses:
            print("No courses in the system.")
            return
        
        print(f"{'ID':<8} {'Name':<25} {'Instructor':<15} {'Credits':<8} {'Enrollment':<15}")
        print("-" * 80)
        
        for course in self.manager.courses.values():
            print(f"{course.course_id:<8} {course.name:<25} {course.instructor:<15} "
                  f"{course.credits:<8} {course.get_availability_info():<15}")
    
    def handle_admin_edit_course(self):
        """Handle editing course details"""
        print("\n--- Edit Course Details ---")
        
        if not self.manager.courses:
            print("No courses available to edit.")
            return
        
        print("Available courses:")
        for i, course in enumerate(self.manager.courses.values(), 1):
            print(f"{i}. {course.course_id} - {course.name}")
        
        try:
            choice = int(self.get_user_input("\nEnter course number to edit: "))
            course_list = list(self.manager.courses.values())
            if 1 <= choice <= len(course_list):
                selected_course = course_list[choice - 1]
                
                print(f"\nEditing: {selected_course.name}")
                print("Enter new information (press Enter to keep current value):")
                
                new_name = input(f"New name ({selected_course.name}): ").strip()
                new_instructor = input(f"New instructor ({selected_course.instructor}): ").strip()
                new_description = input(f"New description ({selected_course.description}): ").strip()
                
                try:
                    new_credits = input(f"New credits ({selected_course.credits}): ").strip()
                    new_capacity = input(f"New capacity ({selected_course.max_capacity}): ").strip()
                    
                    kwargs = {}
                    if new_name:
                        kwargs['name'] = new_name
                    if new_instructor:
                        kwargs['instructor'] = new_instructor
                    if new_description:
                        kwargs['description'] = new_description
                    if new_credits:
                        kwargs['credits'] = int(new_credits)
                    if new_capacity:
                        kwargs['max_capacity'] = int(new_capacity)
                    
                    if self.manager.current_user.edit_course(self.manager, selected_course.course_id, **kwargs):
                        print("Course updated successfully!")
                    else:
                        print("Failed to update course.")
                        
                except ValueError:
                    print("Credits and capacity must be numbers.")
            else:
                print("Invalid choice.")
        except ValueError:
            print("Please enter a valid number.")
    
    def handle_admin_view_students(self):
        """Handle viewing all students"""
        print("\n--- All Students ---")
        
        if not self.manager.students:
            print("No students in the system.")
            return
        
        print(f"{'ID':<8} {'Name':<20} {'Email':<25} {'Major':<20} {'Courses':<8}")
        print("-" * 85)
        
        for student in self.manager.students.values():
            print(f"{student.student_id:<8} {student.name:<20} {student.email:<25} "
                  f"{student.major:<20} {student.get_course_count():<8}")
    
    def run_student_interface(self):
        """Run the student interface"""
        while True:
            self.display_student_menu()
            choice = self.get_user_input("Enter your choice (1-7): ")
            
            if choice == "1":
                self.handle_student_view_courses()
            elif choice == "2":
                self.handle_student_register_course()
            elif choice == "3":
                self.handle_student_view_my_courses()
            elif choice == "4":
                self.handle_student_drop_course()
            elif choice == "5":
                self.handle_student_edit_profile()
            elif choice == "6":
                self.handle_student_search_courses()
            elif choice == "7":
                self.manager.logout()
                print("Logged out successfully!")
                break
            else:
                print("Invalid choice. Please try again.")
            
            input("\nPress Enter to continue...")
    
    def run_admin_interface(self):
        """Run the admin interface"""
        while True:
            self.display_admin_menu()
            choice = self.get_user_input("Enter your choice (1-6): ")
            
            if choice == "1":
                self.handle_admin_add_course()
            elif choice == "2":
                self.handle_admin_remove_course()
            elif choice == "3":
                self.handle_admin_view_courses()
            elif choice == "4":
                self.handle_admin_edit_course()
            elif choice == "5":
                self.handle_admin_view_students()
            elif choice == "6":
                self.manager.logout()
                print("Logged out successfully!")
                break
            else:
                print("Invalid choice. Please try again.")
            
            input("\nPress Enter to continue...")
    
    def run(self):
        """Main run method"""
        self.display_welcome()
        
        while True:
            self.display_login_menu()
            choice = self.get_user_input("Enter your choice (1-3): ")
            
            if choice == "1":
                if self.student_login():
                    self.run_student_interface()
            elif choice == "2":
                if self.admin_login():
                    self.run_admin_interface()
            elif choice == "3":
                print("\nThank you for using the Course Registration System!")
                self.manager.save_data()
                break
            else:
                print("Invalid choice. Please try again.")

def main():
    """Main function to start the application"""
    try:
        system = RegistrationSystem()
        system.run()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user.")
        print("Saving data...")
        system.manager.save_data()
        print("Goodbye!")
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        print("Please restart the application.")

if __name__ == "__main__":
    main() 