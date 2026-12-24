
# Training Course Management System (TCMS)

A full-stack web application developed as a practice project for the Ajira Portal ICT Officer practical examination.

## 1. Project Overview

A government training institution currently uses manual procedures to manage professional training courses and participant registrations.

The Training Course Management System aims to automate course management, participant enrollment, and the approval of training applications.

- Difficulty: Intermediate
- Suggested examination duration: 3 hours
- Total marks: 100

## 2. Project Objectives

- Practice full-stack web application development.
- Understand Django REST Framework.
- Implement JWT authentication.
- Implement role-based access control.
- Understand database relationships.
- Develop RESTful APIs.
- Integrate Vue.js with Django.
- Practice business logic and input validation.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Backend | Python and Django |
| REST API | Django REST Framework |
| Frontend | Vue.js 3 |
| Database | MySQL |
| Authentication | JWT |
| API Integration | Axios |
| Navigation | Vue Router |
| Styling | Bootstrap / CSS |
| API Testing | Postman |
| Version Control | Git and GitHub |

## 4. System Architecture

```mermaid
flowchart TD
    A[Vue.js Frontend] <-->|HTTP / JSON / JWT| B[Django REST Framework]
    B <-->|Django ORM| C[(MySQL Database)]
```

## 5. System Users

The system supports two user roles:

- Administrator
- Participant

### Role-Based Permissions

| Functionality | Administrator | Participant |
|---|---|---|
| Login and logout | Yes | Yes |
| View available courses | Yes | Yes |
| Create courses | Yes | No |
| Update courses | Yes | No |
| Delete courses | Yes | No |
| Enroll in courses | No | Yes |
| View all enrollments | Yes | No |
| View own enrollments | No | Yes |
| Approve or reject enrollments | Yes | No |

## 6. Database Design

### 6.1 User Model

Extends Django's AbstractUser.

| Field | Data Type |
|---|---|
| id | Primary Key |
| username | CharField |
| email | EmailField |
| password | Inherited |
| first_name | CharField |
| last_name | CharField |
| role | CharField |

Role choices:

- ADMIN
- PARTICIPANT

### 6.2 Course Model

| Field | Data Type |
|---|---|
| id | Primary Key |
| title | CharField |
| description | TextField |
| start_date | DateField |
| end_date | DateField |
| capacity | PositiveIntegerField |
| created_by | ForeignKey (User) |
| created_at | DateTimeField |
| is_active | BooleanField |

### 6.3 Enrollment Model

| Field | Data Type |
|---|---|
| id | Primary Key |
| course | ForeignKey (Course) |
| participant | ForeignKey (User) |
| status | CharField |
| registered_at | DateTimeField |

Status choices:

- PENDING (default)
- APPROVED
- REJECTED

### 6.4 Entity Relationship Diagram

```mermaid
erDiagram
    USER ||--o{ COURSE : creates
    USER ||--o{ ENROLLMENT : registers
    COURSE ||--o{ ENROLLMENT : contains

    USER {
        int id PK
        string username
        string email
        string role
    }

    COURSE {
        int id PK
        string title
        text description
        date start_date
        date end_date
        int capacity
        int created_by FK
        boolean is_active
    }

    ENROLLMENT {
        int id PK
        int course_id FK
        int participant_id FK
        string status
        datetime registered_at
    }
```

## 7. Functional Requirements

### Task 1: Authentication and Authorization (20 Marks)

- Participant registration.
- User login and logout.
- JWT access and refresh tokens.
- Custom role-based permissions.
- Protected API endpoints.
- Retrieve authenticated user information.

Public registration must not allow users to assign themselves the ADMIN role.

### Task 2: Course Management (20 Marks)

Administrators should be able to:

- Create courses.
- View active courses.
- Update course information.
- Delete courses using soft deletion.

Participants should only be able to view active courses.

### Task 3: Enrollment Management (20 Marks)

Participants should be able to:

- Enroll in courses.
- View their own enrollments.
- Track enrollment status.

Administrators should be able to:

- View all enrollments.
- Approve enrollments.
- Reject enrollments.

### Enrollment Workflow

```mermaid
flowchart TD
    A[Administrator Creates Course]
    A --> B[Participant Enrolls]
    B --> C[PENDING]
    C --> D{Administrator Reviews}
    D --> E[APPROVED]
    D --> F[REJECTED]
```

### Task 4: Business Logic and Validation (10 Marks)

1. Participants cannot enroll in the same course twice.
2. Participants cannot enroll in inactive courses.
3. Course capacity must be greater than zero.
4. Course end date cannot be before its start date.
5. Only administrators can update enrollment status.
6. Approved enrollments must not exceed course capacity.
7. Participants cannot access other participants' enrollments.

## 8. REST API Endpoints

### 8.1 Authentication APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/auth/register/ | Register participant |
| POST | /api/auth/login/ | Login user |
| POST | /api/auth/refresh/ | Refresh token |
| POST | /api/auth/logout/ | Logout user |
| GET | /api/auth/me/ | Current user details |

### 8.2 Course APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/courses/create/ | Create course |
| GET | /api/courses/list/ | List courses |
| GET | /api/courses/&lt;id&gt;/ | Course details |
| PUT | /api/courses/update/&lt;id&gt;/ | Update course |
| DELETE | /api/courses/delete/&lt;id&gt;/ | Soft delete course |

### 8.3 Enrollment APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/enrollments/create/ | Enroll in course |
| GET | /api/enrollments/list/ | List enrollments |
| PUT | /api/enrollments/status/&lt;id&gt;/ | Update enrollment status |

## 9. Frontend Requirements (25 Marks)

### Administrator Dashboard

- Total courses.
- Total enrollments.
- Pending enrollments.
- Approved enrollments.
- Create, edit and delete courses.
- Approve or reject enrollments.

### Participant Dashboard

- View available courses.
- Enroll in courses.
- View personal enrollments.
- Track enrollment status.

### Required Pages

- Login
- Registration
- Administrator Dashboard
- Participant Dashboard
- Course List
- Create Course
- Edit Course
- Enrollment Management
- My Enrollments

### Vue.js Concepts

| Concept | Application |
|---|---|
| ref() | Manage reactive data |
| onMounted() | Fetch API data |
| v-model | Handle form inputs |
| v-for | Display lists |
| v-if | Conditional rendering |
| @click | Handle click events |
| @submit.prevent | Submit forms |
| Axios | HTTP requests |
| Vue Router | Page navigation |
| Props | Component communication |
| computed() | Filter and derive data |

## 10. Project Structure

### Django Backend

```text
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
```

### Vue.js Frontend

```text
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
```

## 11. API Testing (5 Marks)

Test the API endpoints using Postman.

| Test Scenario | Expected Status Code |
|---|---|
| Successfully create course | 201 Created |
| Retrieve courses | 200 OK |
| Missing required field | 400 Bad Request |
| Request without JWT | 401 Unauthorized |
| Participant creates course | 403 Forbidden |
| Course does not exist | 404 Not Found |
| Duplicate enrollment | 409 Conflict |
| Update enrollment status | 200 OK |
| Delete course | 204 No Content |

## 12. Security Requirements

- JWT authentication.
- Password hashing.
- Role-based authorization.
- Input validation.
- Protection against unauthorized data access.
- Explicit serializer fields.
- Secure environment variables.
- Refresh token invalidation during logout.

## 13. Development Roadmap

- [ ] Lesson 1: Django setup and MySQL configuration
- [ ] Lesson 2: Custom user model and database relationships
- [ ] Lesson 3: Django REST Framework serializers
- [ ] Lesson 4: Registration, login and JWT authentication
- [ ] Lesson 5: Custom permissions and role-based authorization
- [ ] Lesson 6: Course CRUD APIs using APIView
- [ ] Lesson 7: Enrollment APIs and business logic
- [ ] Lesson 8: API testing using Postman
- [ ] Lesson 9: Vue.js setup and Vue Router
- [ ] Lesson 10: Vue registration and login forms
- [ ] Lesson 11: Vue CRUD operations using Axios
- [ ] Lesson 12: Administrator and participant dashboards
- [ ] Lesson 13: Search, filtering and pagination
- [ ] Lesson 14: Complete timed practical examination

## 14. Reference Project

This project is inspired by the programming concepts covered in the following PSRS preparation repository:

[PSRS Preparation Project](https://github.com/KijaziAbraham/psrs_prep)

The TCMS project implements an independent scenario for learning and examination preparation.

## 15. Developer

**Witness Sostenes Nshobairwe**

Software Developer | Software Engineer

Developed for Ajira Portal practical examination preparation.

## 16. Project Status

Under development.
