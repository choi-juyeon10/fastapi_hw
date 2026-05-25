from fastapi import FastAPI
from pydantic import BaseModel
import json

app = FastAPI()

FILE_NAME = "courses.json"


class Course(BaseModel):
    course_name: str
    year: str
    semester: str
    grade: str


def read_courses():
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        return json.load(file)


def save_courses(courses):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(courses, file, ensure_ascii=False, indent=2)


@app.get("/courses")
def get_courses():
    return read_courses()


@app.post("/courses")
def add_course(course: Course):
    courses = read_courses()

    courses.append(course.dict())

    save_courses(courses)

    return {
        "message": "수강기록이 추가되었습니다.",
        "data": course
    }