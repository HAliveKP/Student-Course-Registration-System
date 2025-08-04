# 🎓 Student Course Registration System

A comprehensive **web-based course registration system** built with Python Flask, featuring modern UI design and robust OOP architecture.

## ✨ Features

### 🎨 **Modern Web Interface**
- **Beautiful UI/UX** - Modern glassmorphism design with gradients
- **Responsive Design** - Works perfectly on all devices
- **Smooth Animations** - Professional hover effects and transitions
- **Interactive Elements** - Rich user interactions and feedback

### 👥 **User Roles**

#### **Student Features**
- 📚 Browse available courses
- ➕ Register for courses
- ❌ Drop courses
- 🔍 Search courses by keyword
- 👤 Edit profile information
- 📊 View enrollment status

#### **Admin Features**
- ➕ Add new courses
- ❌ Remove courses
- ✏️ Edit course details
- 📋 View all enrollments
- 👥 Manage student data
- 📊 System overview

### 🏗️ **Technical Architecture**

#### **OOP Design (5 Classes)**
- `Course` - Course management and enrollment
- `Student` - Student data and course registration
- `Admin` - Administrative functions
- `CourseManager` - Main system controller
- `RegistrationSystem` - CLI interface

#### **Web Technologies**
- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Styling**: Modern CSS with gradients and animations
- **Data**: JSON file storage
- **Icons**: Font Awesome 6

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/course-registration-system.git
   cd course-registration-system
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Access the web application**
   - Open your browser
   - Go to: `http://localhost:5000`

## 👤 Sample Login Credentials

### Students
- **ID**: `S001` | **Name**: Alice Johnson
- **ID**: `S002` | **Name**: Bob Smith  
- **ID**: `S003` | **Name**: Carol Davis

### Admin
- **ID**: `A001` | **Name**: Admin User

## 📁 Project Structure

```
course-registration-system/
├── app.py                          # Flask web application
├── course_registration_system.py   # Core OOP classes
├── requirements.txt                # Python dependencies
├── registration_data.json          # Data storage
├── templates/                      # HTML templates
│   ├── base.html                   # Base template with modern CSS
│   ├── index.html                  # Home page
│   ├── login.html                  # Login page
│   ├── student_dashboard.html      # Student dashboard
│   ├── admin_dashboard.html        # Admin dashboard
│   ├── edit_profile.html           # Profile editing
│   ├── search_results.html         # Course search results
│   ├── add_course.html             # Add course form
│   └── edit_course.html            # Edit course form
├── README.md                       # This file
└── .gitignore                      # Git ignore rules
```

## 🎨 Design Features

### **Modern CSS Enhancements**
- **Glassmorphism Effects** - Frosted glass cards and navigation
- **Gradient Backgrounds** - Beautiful purple-to-blue gradients
- **Smooth Animations** - Floating elements, fade-ins, hover effects
- **Responsive Design** - Mobile-first approach
- **Custom Scrollbar** - Beautiful gradient scrollbar
- **Interactive Elements** - Rich hover and click feedback

### **Color Scheme**
- **Primary**: Purple to Blue gradient (#667eea → #764ba2)
- **Success**: Green gradient (#10b981 → #059669)
- **Danger**: Red gradient (#ef4444 → #dc2626)
- **Info**: Blue gradient (#3b82f6 → #2563eb)

## 🔧 Development

### Running in Development Mode
```bash
python app.py
```

### Running Tests
```bash
python test_system.py
```

### Command Line Interface
```bash
python course_registration_system.py
```

## 📊 System Capabilities

### **Data Management**
- ✅ JSON-based data persistence
- ✅ Automatic data loading/saving
- ✅ Sample data initialization
- ✅ User authentication system

### **Course Management**
- ✅ Add/Remove/Edit courses
- ✅ Enrollment tracking
- ✅ Capacity management
- ✅ Course search functionality

### **Student Management**
- ✅ Course registration/dropping
- ✅ Profile management
- ✅ Enrollment history
- ✅ GPA tracking

### **Admin Features**
- ✅ Full system administration
- ✅ Course management
- ✅ Student overview
- ✅ Enrollment statistics

## 🌟 Key Learning Objectives

This project demonstrates:

### **Object-Oriented Programming**
- ✅ **Classes & Objects** - 5 well-structured classes
- ✅ **Encapsulation** - Private attributes, public methods
- ✅ **Inheritance** - Extensible class hierarchy
- ✅ **Polymorphism** - Different implementations for different user types
- ✅ **Abstraction** - Complex operations simplified through methods

### **Python Programming**
- ✅ **Data Structures** - Lists, dictionaries, JSON
- ✅ **File Handling** - JSON read/write operations
- ✅ **Error Handling** - Try-catch blocks and validation
- ✅ **Functions & Methods** - Modular code organization
- ✅ **Input Validation** - User input sanitization

### **Web Development**
- ✅ **Flask Framework** - Web application development
- ✅ **HTML/CSS** - Frontend development
- ✅ **Bootstrap** - Responsive UI framework
- ✅ **Session Management** - User authentication
- ✅ **Form Handling** - Data input and processing

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- **Bootstrap 5** - For responsive UI components
- **Font Awesome** - For beautiful icons
- **Flask** - For the web framework
- **Inter Font** - For modern typography

---

## 🎉 **Ready to Use!**

Your Course Registration System is now ready with:
- ✅ **Modern Web Interface** - Beautiful, responsive design
- ✅ **Robust Backend** - Solid OOP architecture
- ✅ **Complete Functionality** - All features implemented
- ✅ **Professional Appearance** - Enterprise-grade UI/UX

**Start exploring at `http://localhost:5000`!** 🚀 