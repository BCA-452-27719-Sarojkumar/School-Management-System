# Data Flow Diagram: School Management System

This document presents a professional Data Flow Diagram (DFD) for the `School Management System` project implemented with `HTML`, `CSS`, `JavaScript`, `PHP`, and `MySQL`.

## Level 0 DFD (Context Diagram)

```mermaid
flowchart LR
    student["Student"]
    teacher["Teacher"]
    registrar["Registrar"]
    admin["Admin"]

    system(("School Management System"))

    student -->|"Registration details, login credentials, feedback requests"| system
    system -->|"Approval status, study load, schedule, grades, notifications"| student

    teacher -->|"Login credentials, grade submissions, class access requests"| system
    system -->|"Assigned schedule, class list, announcements"| teacher

    registrar -->|"Approval decisions, study load assignments, announcements, report requests"| system
    system -->|"Applications, student records, feedback, reports, grades data"| registrar

    admin -->|"User management data, department/building data, settings updates"| system
    system -->|"Dashboard metrics, audit logs, user records, announcements"| admin
```

## Level 1 DFD

```mermaid
flowchart LR
    student["Student"]
    teacher["Teacher"]
    registrar["Registrar"]
    admin["Admin"]

    p1(("1.0 Authentication\nand Registration"))
    p2(("2.0 Student\nAcademic Services"))
    p3(("3.0 Teacher\nAcademic Services"))
    p4(("4.0 Registrar\nOperations"))
    p5(("5.0 Admin\nManagement"))
    p6(("6.0 Notification\nand Audit Control"))

    d1[("D1 Users")]
    d2[("D2 Subjects")]
    d3[("D3 Study Loads")]
    d4[("D4 Schedules")]
    d5[("D5 Grades")]
    d6[("D6 Buildings / Rooms")]
    d7[("D7 Departments")]
    d8[("D8 Announcements")]
    d9[("D9 Notifications")]
    d10[("D10 Feedback")]
    d11[("D11 Audit Logs")]
    d12[("D12 System Settings")]

    student -->|"Registration form, login details"| p1
    p1 -->|"Account status, login response"| student
    p1 <--> d1
    p1 --> d9
    p1 --> d11

    student -->|"View requests for study load, schedule, grades"| p2
    p2 -->|"Study load, class schedule, grades, dashboard data"| student
    p2 <--> d3
    p2 <--> d4
    p2 <--> d5
    p2 <--> d8
    p2 <--> d9
    p2 --> d10

    teacher -->|"Login, class access, grade submission"| p3
    p3 -->|"Assigned classes, schedule, dashboard data"| teacher
    p3 <--> d1
    p3 <--> d3
    p3 <--> d4
    p3 <--> d5
    p3 <--> d8
    p3 --> d11

    registrar -->|"Approve/reject applications, assign subjects, manage reports"| p4
    p4 -->|"Applications, student load details, reports, feedback data"| registrar
    p4 <--> d1
    p4 <--> d2
    p4 <--> d3
    p4 <--> d4
    p4 <--> d5
    p4 <--> d8
    p4 <--> d10
    p4 --> d9
    p4 --> d11

    admin -->|"Manage users, buildings, departments, settings, announcements"| p5
    p5 -->|"Dashboard data, audit records, configuration data"| admin
    p5 <--> d1
    p5 <--> d5
    p5 <--> d6
    p5 <--> d7
    p5 <--> d8
    p5 <--> d11
    p5 <--> d12

    p6 <--> d9
    p6 <--> d11
    p6 -->|"Activity alerts and logs"| registrar
    p6 -->|"System alerts and logs"| admin
```

## Process Description

### 1.0 Authentication and Registration
- Handles student registration and all user login operations.
- Validates credentials, checks approval status, and creates session access.
- Stores and retrieves user account data from `Users`.

### 2.0 Student Academic Services
- Provides student dashboard, study load, class schedule, grades, announcements, and notifications.
- Accepts student feedback or inquiry messages.

### 3.0 Teacher Academic Services
- Provides teacher dashboard, class schedule, and assigned class information.
- Accepts grade submission and updates academic records.

### 4.0 Registrar Operations
- Reviews and approves or rejects student applications.
- Assigns study loads, manages grades, resolves feedback, posts announcements, and generates reports.

### 5.0 Admin Management
- Manages users, departments, buildings, announcements, grades overview, audit logs, and system settings.
- Maintains master data required by the institution.

### 6.0 Notification and Audit Control
- Maintains system notifications and audit trails.
- Tracks major user actions and supports system monitoring.

## Data Store Description

- `D1 Users`: Student, teacher, registrar, and admin account records.
- `D2 Subjects`: Subject catalog with code, name, units, course, and year level.
- `D3 Study Loads`: Subject assignments for each student.
- `D4 Schedules`: Time-table and room allocation data.
- `D5 Grades`: Midterm and final grade records.
- `D6 Buildings / Rooms`: Campus building and room information.
- `D7 Departments`: Department master records.
- `D8 Announcements`: Notices published for different audiences.
- `D9 Notifications`: User-specific alerts and system notifications.
- `D10 Feedback`: Student inquiry and issue records.
- `D11 Audit Logs`: Activity tracking for system actions.
- `D12 System Settings`: Institution-wide configuration values.

## Report-Ready Summary

The DFD shows that the `School Management System` is centered around a role-based architecture where `Student`, `Teacher`, `Registrar`, and `Admin` interact with dedicated processes. These processes exchange data with a centralized MySQL database containing user records, academic records, schedules, notifications, audit logs, and configuration tables. The model ensures structured data movement, controlled access, and clear separation of responsibilities across the institution.
