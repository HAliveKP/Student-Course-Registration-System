from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from course_registration_system import CourseManager, Course, Student, Admin
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this in production

# Initialize the course manager
course_manager = CourseManager()

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page"""
    if request.method == 'POST':
        user_type = request.form.get('user_type')
        user_id = request.form.get('user_id')
        
        if course_manager.authenticate_user(user_id, user_type):
            session['user_id'] = user_id
            session['user_type'] = user_type
            session['user_name'] = course_manager.current_user.name
            flash(f'Welcome, {course_manager.current_user.name}!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid credentials. Please try again.', 'error')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    course_manager.logout()
    flash('You have been logged out successfully.', 'info')
    return redirect(url_for('index'))

@app.route('/dashboard')
def dashboard():
    """User dashboard"""
    if 'user_id' not in session:
        flash('Please login first.', 'error')
        return redirect(url_for('login'))
    
    user_type = session.get('user_type')
    user_name = session.get('user_name')
    
    if user_type == 'student':
        student = course_manager.students.get(session['user_id'])
        registered_courses = course_manager.get_student_courses(session['user_id'])
        available_courses = course_manager.view_available_courses()
        return render_template('student_dashboard.html', 
                             student=student, 
                             registered_courses=registered_courses,
                             available_courses=available_courses,
                             user_name=user_name)
    else:
        all_courses = list(course_manager.courses.values())
        all_students = list(course_manager.students.values())
        return render_template('admin_dashboard.html', 
                             courses=all_courses,
                             students=all_students,
                             user_name=user_name)

@app.route('/register_course/<course_id>')
def register_course(course_id):
    """Register student for a course"""
    if 'user_id' not in session or session.get('user_type') != 'student':
        flash('Access denied.', 'error')
        return redirect(url_for('dashboard'))
    
    if course_manager.register_student_for_course(session['user_id'], course_id):
        course_manager.save_data()
        flash(f'Successfully registered for {course_manager.courses[course_id].name}!', 'success')
    else:
        flash('Registration failed. Course might be full or you\'re already registered.', 'error')
    
    return redirect(url_for('dashboard'))

@app.route('/drop_course/<course_id>')
def drop_course(course_id):
    """Drop a course"""
    if 'user_id' not in session or session.get('user_type') != 'student':
        flash('Access denied.', 'error')
        return redirect(url_for('dashboard'))
    
    if course_manager.drop_student_from_course(session['user_id'], course_id):
        course_manager.save_data()
        flash(f'Successfully dropped {course_manager.courses[course_id].name}!', 'success')
    else:
        flash('Failed to drop course.', 'error')
    
    return redirect(url_for('dashboard'))

@app.route('/edit_profile', methods=['GET', 'POST'])
def edit_profile():
    """Edit student profile"""
    if 'user_id' not in session or session.get('user_type') != 'student':
        flash('Access denied.', 'error')
        return redirect(url_for('dashboard'))
    
    student = course_manager.students.get(session['user_id'])
    
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        major = request.form.get('major')
        
        student.update_profile(name=name, email=email, major=major)
        course_manager.save_data()
        session['user_name'] = name
        flash('Profile updated successfully!', 'success')
        return redirect(url_for('dashboard'))
    
    return render_template('edit_profile.html', student=student)

@app.route('/search_courses')
def search_courses():
    """Search courses"""
    if 'user_id' not in session:
        flash('Please login first.', 'error')
        return redirect(url_for('login'))
    
    keyword = request.args.get('keyword', '')
    if keyword:
        results = course_manager.search_courses(keyword)
    else:
        results = []
    
    return render_template('search_results.html', courses=results, keyword=keyword)

@app.route('/admin/add_course', methods=['GET', 'POST'])
def add_course():
    """Add new course (admin only)"""
    if 'user_id' not in session or session.get('user_type') != 'admin':
        flash('Access denied.', 'error')
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        course_id = request.form.get('course_id')
        name = request.form.get('name')
        instructor = request.form.get('instructor')
        credits = int(request.form.get('credits'))
        max_capacity = int(request.form.get('max_capacity'))
        description = request.form.get('description', '')
        
        if course_id in course_manager.courses:
            flash('Course ID already exists.', 'error')
        else:
            admin = course_manager.admins[session['user_id']]
            if admin.add_course(course_manager, course_id, name, instructor, credits, max_capacity, description):
                course_manager.save_data()
                flash('Course added successfully!', 'success')
                return redirect(url_for('dashboard'))
            else:
                flash('Failed to add course.', 'error')
    
    return render_template('add_course.html')

@app.route('/admin/remove_course/<course_id>')
def remove_course(course_id):
    """Remove course (admin only)"""
    if 'user_id' not in session or session.get('user_type') != 'admin':
        flash('Access denied.', 'error')
        return redirect(url_for('dashboard'))
    
    if course_id in course_manager.courses:
        course_name = course_manager.courses[course_id].name
        admin = course_manager.admins[session['user_id']]
        if admin.remove_course(course_manager, course_id):
            course_manager.save_data()
            flash(f'Course "{course_name}" removed successfully!', 'success')
        else:
            flash('Failed to remove course.', 'error')
    else:
        flash('Course not found.', 'error')
    
    return redirect(url_for('dashboard'))

@app.route('/admin/edit_course/<course_id>', methods=['GET', 'POST'])
def edit_course(course_id):
    """Edit course (admin only)"""
    if 'user_id' not in session or session.get('user_type') != 'admin':
        flash('Access denied.', 'error')
        return redirect(url_for('dashboard'))
    
    course = course_manager.courses.get(course_id)
    if not course:
        flash('Course not found.', 'error')
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        name = request.form.get('name')
        instructor = request.form.get('instructor')
        credits = int(request.form.get('credits'))
        max_capacity = int(request.form.get('max_capacity'))
        description = request.form.get('description', '')
        
        admin = course_manager.admins[session['user_id']]
        if admin.edit_course(course_manager, course_id, 
                           name=name, instructor=instructor, 
                           credits=credits, max_capacity=max_capacity, 
                           description=description):
            course_manager.save_data()
            flash('Course updated successfully!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Failed to update course.', 'error')
    
    return render_template('edit_course.html', course=course)

@app.route('/api/courses')
def api_courses():
    """API endpoint for courses"""
    courses = [course.to_dict() for course in course_manager.courses.values()]
    return jsonify(courses)

@app.route('/api/students')
def api_students():
    """API endpoint for students"""
    students = [student.to_dict() for student in course_manager.students.values()]
    return jsonify(students)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000) 