from fastapi import FastAPI
from routes import auth, students_route, courses_route, enrollment, users_route
from database import Base, engine
import models  # This imports all models from models/__init__.py


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="University of Spoken English",
    description="Insitute Management System",
    version="1.0.0"
    )
app.include_router(students_route.router)
app.include_router(courses_route.router)
app.include_router(users_route.router)
app.include_router(enrollment.router)
app.include_router(auth.router)
@app.get("/")
def root():
    return {"Message":"This is the home page"}
