import sqlite3
from datetime import date, timedelta

from werkzeug.security import generate_password_hash


def hash_password(password):
    # Werkzeug, the same hashing app.py verifies against. A SHA-256 hexdigest
    # here made every seeded account unable to log in.
    return generate_password_hash(password)

def create_database():
    conn = sqlite3.connect('study_mate.db')
    c = conn.cursor()
    
    # جدول المستخدمين
    c.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL,
        role TEXT DEFAULT 'student'  -- يمكن أن يكون 'student' أو 'professor' أو 'admin'
    )
    ''')
    
    # جدول الكورسات
    c.execute('''
    CREATE TABLE IF NOT EXISTS courses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        code TEXT NOT NULL UNIQUE,
        instructor_id INTEGER,
        FOREIGN KEY (instructor_id) REFERENCES users(id)
    )
    ''')
    
    # جدول التسجيلات
    c.execute('''
    CREATE TABLE IF NOT EXISTS enrollments (
        user_id INTEGER,
        course_id INTEGER,
        enrollment_date TEXT DEFAULT CURRENT_TIMESTAMP,
        progress REAL DEFAULT 0,
        FOREIGN KEY (user_id) REFERENCES users(id),
        FOREIGN KEY (course_id) REFERENCES courses(id),
        PRIMARY KEY (user_id, course_id)
    )
    ''')
    
    # جدول الواجبات
    c.execute('''
    CREATE TABLE IF NOT EXISTS assignments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        description TEXT,
        due_date TEXT NOT NULL,
        course_id INTEGER,
        FOREIGN KEY (course_id) REFERENCES courses(id)
    )
    ''')
    
    # إضافة بيانات أولية
    if c.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0:
        add_sample_data(c)
    
    conn.commit()
    conn.close()
    print("تم إنشاء قاعدة البيانات بنجاح!")

def add_sample_data(cursor):
    # إضافة مستخدمين
    students = [
        ('Marwan Soliman', 'marwan223101334@nmu.edu.eg', hash_password('223101334')),
        ('Malak Mahmoud', 'malak223101353@nmu.edu.eg', hash_password('223101353')),
        ('Mariem Dagher', 'mariem223101343@nmu.edu.eg', hash_password('223101343')),
        ('Nourhan Ayman', 'nourhan223101375@nmu.edu.eg', hash_password('223101375')),
        ('Mariem Shreif', 'mariem223101340@nmu.edu.eg', hash_password('223101340')),
        ('Dr. Ahmed Hassan', 'ahmed.hassan@nmu.edu.eg', hash_password('prof12345')),
        # ... باقي الطلاب
    ]
    cursor.executemany(
        'INSERT OR IGNORE INTO users (name, email, password) VALUES (?, ?, ?)', students)

    # أستاذ مسؤول عن الكورسات
    instructor_id = cursor.execute(
        "SELECT id FROM users WHERE email=?", ('ahmed.hassan@nmu.edu.eg',)).fetchone()[0]

    # إضافة كورسات
    courses = [
        ('Computer Programming', 'CS101', instructor_id),
        ('Advanced Mathematics', 'MATH202', instructor_id),
        ('Database Systems', 'DB301', instructor_id)
    ]
    cursor.executemany(
        'INSERT OR IGNORE INTO courses (name, code, instructor_id) VALUES (?, ?, ?)', courses)

    # إضافة تسجيلات مع نسبة تقدم
    enrollments = [
        (1, 1, 65.0),  # طالب ID 1 مسجل في كورس ID 1
        (2, 1, 40.0),
        (2, 2, 25.0),
        # ... المزيد من التسجيلات
    ]
    cursor.executemany(
        'INSERT OR IGNORE INTO enrollments (user_id, course_id, progress) VALUES (?, ?, ?)',
        enrollments)

    # إضافة واجبات قادمة
    assignments = [
        ('Problem set 3', 'Loops, functions and file I/O.', 1,
         (date.today() + timedelta(days=3)).isoformat()),
        ('Midterm revision sheet', 'Chapters 1-5.', 2,
         (date.today() + timedelta(days=7)).isoformat()),
        ('ER diagram task', 'Design an ER diagram for a library system.', 3,
         (date.today() + timedelta(days=10)).isoformat()),
    ]
    cursor.executemany(
        'INSERT INTO assignments (title, description, course_id, due_date) VALUES (?, ?, ?, ?)',
        assignments)
