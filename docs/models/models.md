# Database Models

This document describes the SQLAlchemy models used in the Academic SSA API.

## Overview

The API uses SQLAlchemy ORM to define database tables. All models inherit from `Base` and are located in `app/models/`.

## User Model

- **Table**: `users`
- **Fields**:
  - `id` (Integer, Primary Key)
  - `email` (String, Unique)
  - `full_name` (String, Optional)
  - `hashed_password` (String)
  - `is_active` (Boolean, Default: True)
  - `is_superuser` (Boolean, Default: False)
  - `role` (String, Default: "student")
  - `created_at` (DateTime)

- **Relationships**:
  - `student_profile` (One-to-One with Student)
  - `teacher_profile` (One-to-One with Teacher)

## Student Model

- **Table**: `students`
- **Fields**:
  - `id` (Integer, Primary Key)
  - `user_id` (Integer, Foreign Key to users.id)
  - `grade` (String, Optional)
  - `enrollment_date` (String, Optional)

- **Relationships**:
  - `user` (Back-reference to User)
  - `attendance_records` (One-to-Many with AttendanceRecord)
  - `grades` (One-to-Many with Grade)

## Teacher Model

- **Table**: `teachers`
- **Fields**:
  - `id` (Integer, Primary Key)
  - `user_id` (Integer, Foreign Key to users.id)
  - `department` (String, Optional)
  - `hire_date` (String, Optional)

- **Relationships**:
  - `user` (Back-reference to User)
  - `classrooms` (One-to-Many with Classroom)
  - `subjects` (One-to-Many with Subject)

## Classroom Model

- **Table**: `classrooms`
- **Fields**:
  - `id` (Integer, Primary Key)
  - `name` (String)
  - `section` (String, Optional)
  - `teacher_id` (Integer, Foreign Key to teachers.id, Optional)

- **Relationships**:
  - `teacher` (Back-reference to Teacher)

## Subject Model

- **Table**: `subjects`
- **Fields**:
  - `id` (Integer, Primary Key)
  - `name` (String)
  - `description` (String, Optional)
  - `teacher_id` (Integer, Foreign Key to teachers.id, Optional)

- **Relationships**:
  - `teacher` (Back-reference to Teacher)
  - `grades` (One-to-Many with Grade)

## AttendanceRecord Model

- **Table**: `attendance_records`
- **Fields**:
  - `id` (Integer, Primary Key)
  - `student_id` (Integer, Foreign Key to students.id)
  - `date` (Date)
  - `status` (String, Default: "present")
  - `remarks` (String, Optional)

- **Relationships**:
  - `student` (Back-reference to Student)

## Grade Model

- **Table**: `grades`
- **Fields**:
  - `id` (Integer, Primary Key)
  - `student_id` (Integer, Foreign Key to students.id)
  - `subject_id` (Integer, Foreign Key to subjects.id)
  - `term` (String)
  - `value` (String)
  - `comments` (String, Optional)

- **Relationships**:
  - `student` (Back-reference to Student)
  - `subject` (Back-reference to Subject)

## Notes

- All models use SQLAlchemy relationships for data integrity.
- Foreign keys ensure referential integrity.
- The database is initialized using `app/db/init_db.py`.