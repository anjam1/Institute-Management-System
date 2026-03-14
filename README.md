# University of Spoken English Institute Management System

A modern, scalable RESTful API for managing a spoken English institute, built with FastAPI, SQLAlchemy, and PostgreSQL. This system provides comprehensive management of students, courses, enrollments, and users with JWT-based authentication and role-based authorization.

## Features

- **🔐 Authentication & Authorization**: JWT-based authentication with role-based access control (Admin, Teacher, Staff, Student)
- **👥 Student Management**: Complete CRUD operations for student profiles with validation
- **📚 Course Management**: Create, read, update, and delete academic courses with credit system
- **🎓 Enrollment System**: Manage student-course enrollments with grade tracking
- **👤 User Management**: Secure user registration and profile management
- **🔒 Security**: Password hashing with Argon2, secure token generation with PyJWT
- **🗄️ Database**: PostgreSQL with SQLAlchemy ORM and automatic schema migration
- **🐳 Docker Support**: Containerized deployment with Docker and Docker Compose
- **📝 API Documentation**: Auto-generated OpenAPI documentation available at `/docs`
- **⚡ FastAPI**: High-performance, asynchronous API framework with type hints

## Tech Stack

- **Python 3.12+** - Backend programming language
- **FastAPI** - Modern web framework for building APIs
- **SQLAlchemy** - SQL toolkit and ORM
- **PostgreSQL** - Primary database (with Neon cloud support)
- **Pydantic** - Data validation and settings management
- **PyJWT** - JSON Web Token implementation
- **pwdlib (Argon2)** - Secure password hashing
- **Docker** - Containerization
- **uv** - Fast Python package installer and resolver

## Architecture

### System Overview
The application follows a client-server architecture with containerized deployment:

```mermaid
flowchart TD
    A[Client/Browser] -->|HTTP Requests| B[FastAPI Application]
    B -->|Database Queries| C[(PostgreSQL Database)]

    subgraph D[Docker Containerization]
        B
        C
    end

    E[Docker Compose] -->|Orchestrates| D

    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#e8f5e8
    style D fill:#fff3e0
    style E fill:#fce4ec
```

### Component Interaction
1. **Client Layer**: Web browsers, mobile apps, or API clients send HTTP requests
2. **API Layer**: FastAPI handles request routing, validation, authentication, and business logic
3. **Data Layer**: PostgreSQL stores all application data with SQLAlchemy ORM
4. **Container Layer**: Docker isolates and packages the application and database
5. **Orchestration**: Docker Compose manages multi-container deployment

## Project Structure

```
UniSE/
├── main.py                 # FastAPI application entry point
├── database.py            # Database configuration and session management
├── oauth2.py             # JWT authentication and token management
├── utils.py              # Utility functions (password hashing)
├── pyproject.toml        # Project dependencies and metadata
├── Dockerfile.dev        # Development Docker configuration
├── compose.yaml          # Docker Compose configuration
├── .env                  # Environment variables
│
├── models/               # SQLAlchemy ORM models
│   ├── base_model.py    # Base model with common fields
│   ├── user_model.py    # User model with roles (Admin, Teacher, Staff, Student)
│   ├── students_model.py # Student profile model
│   ├── course_model.py  # Course model with credits
│   └── enrollment_model.py # Enrollment model (student-course relationships)
│
├── schemas/              # Pydantic schemas for request/response validation
│   ├── user_schema.py
│   ├── students_schema.py
│   ├── course_schema.py
│   └── enrollment_schema.py
│
├── services/             # Business logic layer
│   ├── user_services.py
│   ├── student_services.py
│   ├── course_services.py
│   └── enrollment_services.py
│
└── routes/               # API route handlers
    ├── auth.py           # Authentication endpoints
    ├── users_route.py    # User management endpoints
    ├── students_route.py # Student management endpoints
    ├── courses_route.py  # Course management endpoints
    └── enrollment.py     # Enrollment management endpoints
```

## Database Schema

### Core Entities

1. **User** (`users` table)
   - `id`, `username`, `email`, `hashed_password`, `role` (enum), `is_active`
   - One-to-one relationship with Student (for student accounts)

2. **Student** (`students` table)
   - `id`, `name`, `father_name`, `email`, `date_of_birth`, `enrollment_date`
   - Foreign key to `users.id` (optional)
   - One-to-many relationship with Enrollment

3. **Course** (`courses` table)
   - `id`, `title`, `code`, `description`, `instructor`, `credits`
   - One-to-many relationship with Enrollment

4. **Enrollment** (`enrollments` table)
   - `id`, `student_id`, `course_id`, `enrollment_date`, `grade`
   - Many-to-one relationships with Student and Course

## Prerequisites

- Python 3.12+
- PostgreSQL 15+ (or Neon PostgreSQL)
- Docker & Docker Compose (optional, for containerized deployment)
- uv package manager (recommended)

## Installation

### Local Development

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd UniSE
   ```

2. **Create and activate virtual environment**
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   uv sync
   ```

4. **Configure environment variables**
   Create a `.env` file in the project root:
   ```env
   DATABASE_URL=postgresql+psycopg2://username:password@localhost:5432/unise_db
   JWT_SCRETE=your_jwt_secret_key_here_change_this_to_a_secure_random_string
   # For Neon PostgreSQL (as configured in the project):
   # DATABASE_URL=postgresql+psycopg2://neondb_owner:password@ep-ancient-morning-adeaozel-pooler.c-2.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require
   ```

5. **Run database migrations**
   The application automatically creates tables on startup via `Base.metadata.create_all()`.

6. **Start the development server**
   ```bash
   uv run uvicorn main:app --reload
   ```

7. **Access the API documentation**
   - OpenAPI/Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

### Docker Deployment

1. **Build and run with Docker Compose**
   ```bash
   docker-compose -f compose.yaml up --build
   ```

2. **The application will be available at**
   - API: http://localhost:8000
   - Documentation: http://localhost:8000/docs

3. **Stop the containers**
   ```bash
   docker-compose -f compose.yaml down
   ```

## API Endpoints

### Authentication
- `POST /auth/login` - Login with username/password, receive JWT token

### Users (Admin only)
- `GET /users/` - List all users (paginated)
- `GET /users/{id}` - Get user details
- `POST /users/` - Create new user
- `PUT /users/{id}` - Update user
- `DELETE /users/{id}` - Delete user
- `PUT /users/{id}/change-password` - Change password

### Students (Admin only)
- `GET /students/` - List all students (paginated)
- `GET /students/{id}` - Get student details
- `POST /students/` - Create new student
- `PUT /students/{id}` - Update student
- `DELETE /students/{id}` - Delete student

### Courses
- `GET /courses/` - List all courses (paginated) - Public
- `GET /courses/{id}` - Get course details - Authenticated
- `POST /courses/` - Create new course - Admin only
- `PUT /courses/{id}` - Update course - Admin only
- `DELETE /courses/{id}` - Delete course - Admin only

### Enrollments (Admin only)
- `GET /enrollments/` - List all enrollments
- `GET /enrollments/{id}` - Get enrollment details
- `POST /enrollments/` - Create new enrollment
- `PUT /enrollments/{id}` - Update enrollment
- `DELETE /enrollments/{id}` - Delete enrollment
- `PUT /enrollments/{id}/grade` - Update enrollment grade
- `GET /enrollments/student/{student_id}` - Get student's enrollments
- `GET /enrollments/course/{course_id}` - Get course's enrollments

## Authentication & Authorization

### JWT Authentication
1. Login at `/auth/login` with username and password
2. Receive access token in response:
   ```json
   {
     "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
     "token_type": "bearer",
     "user": { ... }
   }
   ```
3. Use token in Authorization header: `Bearer <token>`

### User Roles
- **Admin**: Full access to all endpoints
- **Teacher**: Can view courses and enrollments (future implementation)
- **Staff**: Limited administrative access (future implementation)
- **Student**: Can view own profile and courses (future implementation)

### Protected Endpoints
Most endpoints require Admin role. The `check_role` function in `user_services.py` validates user permissions.

## Configuration

### Environment Variables
- `DATABASE_URL`: PostgreSQL connection string
- `JWT_SCRETE`: JWT secret key (loaded from environment variable, used for token signing)
- `ALGORITHM`: JWT algorithm (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time (default: 30)

### Database Configuration
The project is configured to work with:
1. **Local PostgreSQL**: Update `.env` with local connection string
2. **Neon PostgreSQL**: Cloud PostgreSQL service (default configuration)
3. **Docker PostgreSQL**: Uses `postgres:15` image in `compose.yaml`

## Usage Examples

### 1. User Registration (Admin only)
```bash
curl -X POST "http://localhost:8000/users/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <admin_token>" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "securepassword123",
    "role": "student"
  }'
```

### 2. Login
```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=john_doe&password=securepassword123"
```

### 3. Create Student (Admin only)
```bash
curl -X POST "http://localhost:8000/students/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <admin_token>" \
  -d '{
    "name": "John Doe",
    "father_name": "Robert Doe",
    "email": "john.student@example.com",
    "date_of_birth": "2000-01-15"
  }'
```

### 4. Enroll Student in Course (Admin only)
```bash
curl -X POST "http://localhost:8000/enrollments/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <admin_token>" \
  -d '{
    "student_id": 1,
    "course_id": 1,
    "grade": null
  }'
```

## Development

### Code Architecture
The project follows a layered architecture:
1. **Models**: SQLAlchemy ORM models define database schema
2. **Schemas**: Pydantic models for request/response validation
3. **Services**: Business logic and database operations
4. **Routes**: API endpoint handlers with dependency injection

### Key Patterns
- **Dependency Injection**: Database sessions and authentication injected via FastAPI dependencies
- **Service Layer**: Business logic separated from route handlers
- **DTO Pattern**: Separate schemas for create, update, and response operations
- **Repository Pattern**: Service classes act as data access layer

### Common Development Tasks

#### Adding a New Endpoint
1. Define schema in `schemas/`
2. Add service methods in `services/`
3. Create route handler in `routes/`
4. Include router in `main.py`

#### Database Changes
1. Update model in `models/`
2. Update corresponding schemas
3. Restart application (tables auto-create)

## Future Improvements

1. **Enhanced Role-Based Access**: Fine-grained permissions for Teacher, Staff, and Student roles
2. **Email Notifications**: Send enrollment confirmations and course updates
3. **File Uploads**: Student documents and course materials
4. **Advanced Search**: Filter students and courses with multiple criteria
5. **Reporting**: Generate enrollment reports and analytics
6. **Testing**: Comprehensive test suite with pytest
7. **CI/CD Pipeline**: Automated testing and deployment
8. **Frontend Integration**: React/Vue.js dashboard
9. **API Versioning**: Support for multiple API versions
10. **Rate Limiting**: Protect against abuse

## Troubleshooting

### Common Issues

1. **Database Connection Error**
   - Verify `.env` file has correct `DATABASE_URL`
   - Ensure PostgreSQL is running
   - Check network connectivity for Neon PostgreSQL

2. **JWT Import Error**
   - Run `uv pip install --force-reinstall pyjwt` to fix module issues

3. **Authentication Failures / JWT Errors**
   - Ensure `JWT_SCRETE` is set in your `.env` file
   - Verify the secret key is a secure random string (min 32 characters)
   - Check that `dotenv` is loading environment variables correctly

4. **Port Already in Use**
   - Change port in `uvicorn` command or Docker configuration
   - Kill process using port: `sudo lsof -ti:8000 | xargs kill`

5. **Docker Build Fails**
   - Check Dockerfile syntax
   - Ensure sufficient disk space
   - Run with `--no-cache` flag: `docker-compose build --no-cache`

### Debug Mode
Enable debug logging by setting environment variable:
```bash
export UVICORN_LOG_LEVEL=debug
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make changes with proper testing
4. Submit a pull request with detailed description

## License

This project is for portfolio and educational purposes. Feel free to use as a reference for your own projects.

## Acknowledgments

- Built with [FastAPI](https://fastapi.tiangolo.com/)
- Database powered by [PostgreSQL](https://www.postgresql.org/) and [Neon](https://neon.tech/)
- Authentication with [PyJWT](https://pyjwt.readthedocs.io/)
- Password hashing with [pwdlib](https://pypi.org/project/pwdlib/)

## Contact the Developer

This project was developed as a portfolio piece showcasing FastAPI development skills.

### 📧 Contact Information
- **Email**: anjam.physicist@gmail.com
- **LinkedIn**: [Anjum Haseeb](https://www.linkedin.com/in/anjum-haseeb-5859b2279/)
- **GitHub**: [Anjum Haseeb] - (https://github.com/anjam1)

### 💼 Services Offered
- Custom REST API development with FastAPI and Python
- Database design and optimization with PostgreSQL/SQLAlchemy
- Authentication systems (JWT, OAuth2) and security implementation
- Docker containerization and deployment solutions
- Educational/Institute management systems like this project
- API integration with third-party services

### 🔧 Looking for Similar Projects?
If you need a customized institute management system, educational platform API, or any FastAPI-based solution, feel free to reach out. I can adapt this project to your specific requirements or build new solutions from scratch.

---

**Note**: This is a portfolio project demonstrating modern API development with FastAPI. It includes production-ready patterns while remaining suitable for educational purposes.