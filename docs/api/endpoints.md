# API Endpoints

This document describes the REST API endpoints available in the Academic SSA API.

## Base URL

All endpoints are prefixed with `/api/v1`.

## Authentication

- **POST** `/auth/register` - Register a new user.
  - Body: `UserCreate` (email, password, full_name)
  - Response: `UserRead`

- **POST** `/auth/login` - Login and get access token.
  - Body: `OAuth2PasswordRequestForm` (username=email, password)
  - Response: `Token` (access_token, token_type)

## Users

- **GET** `/users/me` - Get current user info (requires auth).
  - Response: `UserRead`

- **GET** `/users/` - Get all users (requires auth).
  - Response: List of `UserRead`

## Students

- **POST** `/students/` - Create a new student.
  - Body: `StudentCreate`
  - Response: `StudentRead`

- **GET** `/students/` - Get all students.
  - Response: List of `StudentRead`

- **GET** `/students/{student_id}` - Get a specific student.
  - Response: `StudentRead`

## Teachers

- **POST** `/teachers/` - Create a new teacher.
  - Body: `TeacherCreate`
  - Response: `TeacherRead`

- **GET** `/teachers/` - Get all teachers.
  - Response: List of `TeacherRead`

- **GET** `/teachers/{teacher_id}` - Get a specific teacher.
  - Response: `TeacherRead`

## Classrooms

- **POST** `/classrooms/` - Create a new classroom.
  - Body: `ClassroomCreate`
  - Response: `ClassroomRead`

- **GET** `/classrooms/` - Get all classrooms.
  - Response: List of `ClassroomRead`

- **GET** `/classrooms/{classroom_id}` - Get a specific classroom.
  - Response: `ClassroomRead`

## Subjects

- **POST** `/subjects/` - Create a new subject.
  - Body: `SubjectCreate`
  - Response: `SubjectRead`

- **GET** `/subjects/` - Get all subjects.
  - Response: List of `SubjectRead`

- **GET** `/subjects/{subject_id}` - Get a specific subject.
  - Response: `SubjectRead`

## Attendance

- **POST** `/attendance/` - Create a new attendance record.
  - Body: `AttendanceCreate`
  - Response: `AttendanceRead`

- **GET** `/attendance/` - Get all attendance records.
  - Response: List of `AttendanceRead`

- **GET** `/attendance/{record_id}` - Get a specific attendance record.
  - Response: `AttendanceRead`

## Grades

- **POST** `/grades/` - Create a new grade.
  - Body: `GradeCreate`
  - Response: `GradeRead`

- **GET** `/grades/` - Get all grades.
  - Response: List of `GradeRead`

- **GET** `/grades/{grade_id}` - Get a specific grade.
  - Response: `GradeRead`

## Notes

- All endpoints return JSON responses.
- Authentication is required for user-related endpoints.
- Use Swagger UI (`/docs`) for interactive testing.
- Error responses follow standard HTTP status codes.