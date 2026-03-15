# End-to-End Implementation Guide for Academic SSA API

## 1. Introduction

This comprehensive guide covers the end-to-end implementation of the Academic SSA API, a school management system. It includes backend (FastAPI), database (PostgreSQL), and frontend (Next.js) setup, with detailed instructions for building and deploying the full application.

## 2. Project Overview

The Academic SSA API is a RESTful API for managing school operations, including user management, academic records, attendance, and grading. The frontend is a web application built with Next.js for easy interaction.

**Tech Stack:**
- Backend: FastAPI (Python)
- Database: PostgreSQL
- ORM: SQLAlchemy
- Authentication: JWT
- Frontend: Next.js (React)
- HTTP Client: Axios
- Styling: Tailwind CSS (optional)

**Features:**
- User authentication (students, teachers, admins)
- CRUD operations for students, teachers, classrooms, subjects
- Attendance tracking
- Grade management
- Role-based access

## 3. Backend Implementation

### 3.1 Setup

1. **Prerequisites:**
   - Python 3.8+
   - PostgreSQL
   - Git

2. **Clone and Install:**
   ```bash
   git clone <repo-url>
   cd academic-ssa-api
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Database Setup:**
   - Install PostgreSQL
   - Create database: `createdb school_db`
   - Update `app/core/config.py` with your DATABASE_URL

4. **Initialize Database:**
   ```bash
   python -m app.db.init_db
   ```

5. **Run Server:**
   ```bash
   uvicorn app.main:app --reload
   ```
   API available at `http://localhost:8000`

### 3.2 Database Models

The system uses SQLAlchemy models:

- **User**: Base user model with authentication
- **Student**: Extends User with grade, enrollment
- **Teacher**: Extends User with department, hire date
- **Classroom**: Name, section, teacher
- **Subject**: Name, description, teacher
- **AttendanceRecord**: Student, date, status, remarks
- **Grade**: Student, subject, term, value, comments

### 3.3 API Endpoints

All endpoints are under `/api/v1`:

**Authentication:**
- `POST /auth/register` - Register user
- `POST /auth/login` - Login, returns JWT

**Users:**
- `GET /users/me` - Current user info

**Students:**
- `GET /students` - List students
- `POST /students` - Create student
- `GET /students/{id}` - Get student
- `PUT /students/{id}` - Update student
- `DELETE /students/{id}` - Delete student

**Teachers, Classrooms, Subjects, Attendance, Grades:** Similar CRUD endpoints.

### 3.4 Authentication

Uses JWT tokens. Include `Authorization: Bearer <token>` in headers for protected routes.

## 4. Frontend Implementation (Next.js)

### 4.1 Setup

1. **Create Next.js App:**
   ```bash
   npx create-next-app@latest school-ui
   cd school-ui
   npm install axios jwt-decode
   ```

2. **Environment Variables:**
   Create `.env.local`:
   ```
   NEXT_PUBLIC_API_BASE=http://localhost:8000/api/v1
   ```

### 4.2 Folder Structure

```
school-ui/
├── pages/
│   ├── _app.js
│   ├── index.js
│   ├── login.js
│   ├── dashboard.js
│   ├── students/
│   │   ├── index.js
│   │   └── [id].js
│   ├── teachers/
│   ├── classrooms/
│   ├── subjects/
│   ├── attendance/
│   └── grades/
├── components/
│   ├── Layout.js
│   ├── DataTable.js
│   ├── Form.js
│   └── AuthGuard.js
├── lib/
│   ├── api.js
│   ├── auth.js
│   └── utils.js
└── styles/
    └── globals.css
```

### 4.3 API Integration

Create `lib/api.js`:

```javascript
import axios from 'axios';

const API_BASE = process.env.NEXT_PUBLIC_API_BASE;

const api = axios.create({
  baseURL: API_BASE,
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const authAPI = {
  login: (email, password) => api.post('/auth/login', { username: email, password }),
  register: (userData) => api.post('/auth/register', userData),
};

export const studentsAPI = {
  getAll: () => api.get('/students'),
  create: (data) => api.post('/students', data),
  update: (id, data) => api.put(`/students/${id}`, data),
  delete: (id) => api.delete(`/students/${id}`),
};

// Similar for other entities
```

### 4.4 Authentication

Create `lib/auth.js`:

```javascript
import jwtDecode from 'jwt-decode';

export const setToken = (token) => {
  localStorage.setItem('token', token);
};

export const getToken = () => {
  return localStorage.getItem('token');
};

export const removeToken = () => {
  localStorage.removeItem('token');
};

export const isAuthenticated = () => {
  const token = getToken();
  if (!token) return false;
  try {
    const decoded = jwtDecode(token);
    return decoded.exp > Date.now() / 1000;
  } catch {
    return false;
  }
};

export const getUser = () => {
  const token = getToken();
  if (token) {
    return jwtDecode(token);
  }
  return null;
};
```

### 4.5 Pages and Components

**Login Page (`pages/login.js`):**
```javascript
import { useState } from 'react';
import { useRouter } from 'next/router';
import { authAPI } from '../lib/api';
import { setToken } from '../lib/auth';

export default function Login() {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const router = useRouter();

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const response = await authAPI.login(email, password);
      setToken(response.data.access_token);
      router.push('/dashboard');
    } catch (error) {
      alert('Login failed');
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <input type="email" value={email} onChange={(e) => setEmail(e.target.value)} placeholder="Email" />
      <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} placeholder="Password" />
      <button type="submit">Login</button>
    </form>
  );
}
```

**Dashboard (`pages/dashboard.js`):**
```javascript
import { useEffect, useState } from 'react';
import { studentsAPI } from '../lib/api';
import { isAuthenticated } from '../lib/auth';
import { useRouter } from 'next/router';

export default function Dashboard() {
  const [students, setStudents] = useState([]);
  const router = useRouter();

  useEffect(() => {
    if (!isAuthenticated()) {
      router.push('/login');
      return;
    }
    fetchStudents();
  }, []);

  const fetchStudents = async () => {
    try {
      const response = await studentsAPI.getAll();
      setStudents(response.data);
    } catch (error) {
      console.error('Failed to fetch students');
    }
  };

  return (
    <div>
      <h1>Dashboard</h1>
      <h2>Students ({students.length})</h2>
      <ul>
        {students.map(student => (
          <li key={student.id}>{student.user.full_name} - Grade: {student.grade}</li>
        ))}
      </ul>
    </div>
  );
}
```

**Layout Component (`components/Layout.js`):**
```javascript
import Link from 'next/link';
import { removeToken } from '../lib/auth';
import { useRouter } from 'next/router';

export default function Layout({ children }) {
  const router = useRouter();

  const handleLogout = () => {
    removeToken();
    router.push('/login');
  };

  return (
    <div>
      <nav>
        <Link href="/dashboard">Dashboard</Link>
        <Link href="/students">Students</Link>
        <Link href="/teachers">Teachers</Link>
        <button onClick={handleLogout}>Logout</button>
      </nav>
      <main>{children}</main>
    </div>
  );
}
```

**DataTable Component (`components/DataTable.js`):**
```javascript
export default function DataTable({ data, columns, onEdit, onDelete }) {
  return (
    <table>
      <thead>
        <tr>
          {columns.map(col => <th key={col.key}>{col.label}</th>)}
          <th>Actions</th>
        </tr>
      </thead>
      <tbody>
        {data.map(item => (
          <tr key={item.id}>
            {columns.map(col => <td key={col.key}>{item[col.key]}</td>)}
            <td>
              <button onClick={() => onEdit(item)}>Edit</button>
              <button onClick={() => onDelete(item.id)}>Delete</button>
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
```

## 5. Deployment

### Backend Deployment

1. Choose a platform: Heroku, Railway, AWS
2. Set DATABASE_URL environment variable
3. Deploy code
4. Run migrations: `alembic upgrade head`

### Frontend Deployment

1. Build: `npm run build`
2. Deploy to Vercel/Netlify
3. Set NEXT_PUBLIC_API_BASE to production backend URL

## 6. Testing

### Backend Testing

Use pytest for unit and integration tests.

### Frontend Testing

Use Jest and React Testing Library.

## 7. Conclusion

This guide provides a complete blueprint for implementing the Academic SSA system. Start with backend setup, then build the frontend, and finally deploy. Refer to specific docs for details.

For questions or issues, check the project documentation or raise an issue in the repository.