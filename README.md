Witty, I have reviewed your friend's PSRS preparation project on GitHub, including its models, serializers, views, URL configurations, authentication and custom permissions.
The project is a Job Application Management System that covers important practical examination concepts:
•	Custom user models
•	Django REST Framework (DRF)
•	JWT authentication
•	Role-based access control
•	CRUD operations
•	Database relationships
•	ModelSerializer and APIView
•	Input validation
•	HTTP status codes
•	Soft deletion
I recommend developing a different system that covers the same programming concepts, so you learn how to solve unfamiliar problems independently.
Ajira Portal Practical Examination – Practice Project
Project: Training Course Management System (TCMS)
Difficulty: Intermediate
Suggested examination duration: 3 hours
Total marks: 100
1. Project scenario
A government training institution currently uses manual procedures to manage professional training courses and participant registrations.
The institution wants a web-based system that allows administrators to publish training courses, participants to register for courses, and administrators to approve or reject registrations.
You have been assigned as a Software Developer to design and implement this system.
2. Technology stack
Component	Technology
Backend	Python and Django
REST API	Django REST Framework
Frontend	Vue.js 3
Database	MySQL
Authentication	JWT
API integration	Axios
Navigation	Vue Router
Styling	Bootstrap or CSS
API testing	Postman
Vue.js
Frontend application
HTTP · JSON · JWT
Django REST Framework
API and business logic
MySQL
Data storage
3. System users
The system should support two roles.
Functionality	Administrator	Participant
Login and logout	✓	✓
View available courses	✓	✓
Create courses	✓	✗
Update courses	✓	✗
Delete courses	✓	✗
Register for courses	✗	✓
View all registrations	✓	✗
View own registrations		✓
Approve or reject registrations	✓	✗
4. Database design
Create the following three models.
Model 1: User
Extend Django's AbstractUser.
Field	Data type
id	Primary key
username	CharField
email	EmailField
password	Inherited from AbstractUser
first_name	CharField
last_name	CharField
role	CharField with choices
Role choices:
•	ADMIN
•	PARTICIPANT
Model 2: Course
Field	Data type
id	Primary key
title	CharField
description	TextField
start_date	DateField
end_date	DateField
capacity	PositiveIntegerField
created_by	ForeignKey (User)
created_at	DateTimeField
is_active	BooleanField
Model 3: Enrollment
Field	Data type
id	Primary key
course	ForeignKey (Course)
participant	ForeignKey (User)
status	CharField with choices
registered_at	DateTimeField
Enrollment status choices:
•	PENDING (default)
•	APPROVED
•	REJECTED
Entity relationship diagram (ERD)
Relationships:
•	One user can create many courses.
•	One participant can have many enrollments.
•	One course can have many enrollments.
•	Participants and courses have a many-to-many relationship through the Enrollment model.
5. Functional requirements
Task 1: Authentication and authorization (20 marks)
Develop the following functionality:
•	Participant registration.
•	User login using username and password.
•	Generate JWT access and refresh tokens.
•	Logout.
•	Implement custom role-based permissions.
•	Protect authenticated API endpoints.
Business rule: Public registration must not allow participants to assign themselves the ADMIN role.
Task 2: Course management (20 marks)
An administrator should be able to:
•	Create a course.
•	View all active courses.
•	Update course details.
•	Delete a course using soft deletion (is_active=False).
Participants should only be able to view active courses.
Task 3: Enrollment management (20 marks)
A participant should be able to:
•	Register for a course.
•	View their own enrollments.
•	View enrollment status.
An administrator should be able to:
•	View all enrollments.
•	Approve an enrollment.
•	Reject an enrollment.
Administrator creates course
Participant enrolls
PENDING
Administrator reviews enrollment
APPROVED
REJECTED
Task 4: Business logic and validation (10 marks)
Implement the following rules:
1.	A participant cannot enroll in the same course twice.
2.	A participant cannot enroll in an inactive course.
3.	Course capacity must be greater than zero.
4.	Course end date cannot be before the start date.
5.	Only administrators can change enrollment status.
6.	Approved enrollments must not exceed course capacity.
7.	Participants cannot access other participants' enrollments.
6. Required API endpoints
Authentication APIs
Method	Endpoint	Description
POST	/api/auth/register/	Register participant
POST	/api/auth/login/	Login user
POST	/api/auth/refresh/	Refresh token
POST	/api/auth/logout/	Logout user
GET	/api/auth/me/	Current user details
Course APIs
Method	Endpoint	Description
POST	/api/courses/create/	Create course
GET	/api/courses/list/	List courses
GET	/api/courses/<id>/	Course details
PUT	/api/courses/update/<id>/	Update course
DELETE	/api/courses/delete/<id>/	Delete course
Enrollment APIs
Method	Endpoint	Description
POST	/api/enrollments/create/	Enroll in course
GET	/api/enrollments/list/	List enrollments by user role
PUT	/api/enrollments/status/<id>/	Update status
7. Vue.js frontend requirements (25 marks)
Develop the following pages.
Administrator dashboard
Training Management
Administrator
Total courses
12
Total enrollments
45
Pending
15
Approved
30
Manage courses
+ Add course
Course	Capacity	Status	Actions
Python	30	Active	
Database Management	25	Active	
Web Development	40	Active	
Participant dashboard
Available courses
Python Programming
Introduction to Python programming
Capacity: 30
Enroll
Database Management
Learn SQL and relational databases
Capacity: 25
Enroll
Web Development
Develop modern web applications
Capacity: 40
Enroll
My enrollments
Python Programming	Approved
Database Management	Pending
These are example layouts with sample data for you to implement.
All required pages
•	Login
•	Registration
•	Administrator dashboard
•	Participant dashboard
•	Create course
•	Edit course
•	Course list
•	Enrollment management
•	My enrollments
Vue.js concepts to practice
Concept	Application
ref()	Store courses and form data
onMounted()	Fetch data from the API
v-model	Handle form inputs
v-for	Display courses
v-if	Display content depending on roles
@click	Handle button actions
@submit.prevent	Submit forms
Axios	Send HTTP requests
Vue Router	Navigate between pages
Props	Pass data between components
Computed properties	Filter courses
8. Recommended project structure
Django backend
backend/
├── manage.py
├── config/
│   ├── settings.py
│   └── urls.py
├── accounts/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── permissions.py
│   └── urls.py
└── training/
    ├── models.py
    ├── serializers.py
    ├── views.py
    ├── urls.py
    ├── admin.py
    └── tests.py
Vue.js frontend
frontend/
├── src/
│   ├── components/
│   │   └── Navbar.vue
│   ├── views/
│   │   ├── Login.vue
│   │   ├── Register.vue
│   │   ├── AdminDashboard.vue
│   │   ├── ParticipantDashboard.vue
│   │   ├── CourseList.vue
│   │   ├── CreateCourse.vue
│   │   ├── EditCourse.vue
│   │   └── Enrollments.vue
│   ├── router/
│   │   └── index.js
│   ├── services/
│   │   └── api.js
│   ├── App.vue
│   └── main.js
└── package.json
9. API testing (5 marks)
Test the following situations using Postman.
Test scenario	Expected status code
Successfully create course	201
Successfully retrieve courses	200
Missing required field	400
Request without JWT	401
Participant tries to create course	403
Course does not exist	404
Duplicate enrollment	409
Successfully update status	200
Successfully delete course	204
10. Lessons we will follow to build the project
Study roadmap
0/14 completed
 Lesson 1: Project setup and MySQL configuration
 Lesson 2: Custom user model and database relationships
 Lesson 3: Understanding and writing serializers
 Lesson 4: Registration, login and JWT authentication
 Lesson 5: Custom permissions and role-based authorization
 Lesson 6: Course CRUD APIs using APIView
 Lesson 7: Enrollment APIs and business logic
 Lesson 8: API testing using Postman
 Lesson 9: Vue.js project setup and Vue Router
 Lesson 10: Vue registration and login forms
 Lesson 11: Vue CRUD operations using Axios
 Lesson 12: Administrator and participant dashboards
 Lesson 13: Search, filtering and pagination (bonus)
 Lesson 14: Complete timed practical examination
11. Important improvements from your friend's project
Although your friend's project is a useful reference, I noticed some issues you should avoid when implementing your own system:
•	Public registration allows users to supply their own roles.
•	The password reset endpoint does not verify the user's identity.
•	Enrollment-equivalent status values are inconsistent between models and views.
•	Some missing-record checks are incorrect.
•	Serializers should explicitly declare permitted fields rather than unnecessarily exposing all fields.
We will use the same general coding approach, especially ModelSerializer, APIView, custom permissions and JWT, while correcting these issues.
My recommendation: We build this project from scratch, one lesson at a time. I will explain every important line of code, why we write it, how it works, and how it might be tested during an Ajira Portal practical examination.
Start Lesson 1: Project setup

