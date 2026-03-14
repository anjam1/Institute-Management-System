# Import all models so SQLAlchemy can discover them
from .user_model import User
from .students_model import Student
from .course_model import Course
from .enrollment_model import Enrollment
from .base_model import BaseModel
