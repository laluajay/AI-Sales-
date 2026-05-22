COURSES = {
    "python": "Python Masterclass",
    "web": "Web Development Bootcamp",
    "ai": "AI and Machine Learning"
}

def get_available_courses():
    return list(COURSES.keys())

def is_valid_course(course_id):
    return course_id.lower() in COURSES

def get_course_name(course_id):
    return COURSES.get(course_id.lower())
