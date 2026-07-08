import hashlib
import re

from backend.db import get_connection


def validate_name(name):
    name = name.strip()
    if len(name) < 2:
        return False, "Name must be at least 2 characters long."
    if not re.fullmatch(r"[A-Za-z ]+", name):
        return False, "Name can contain only letters and spaces."
    return True, ""


def validate_username(username):
    username = username.strip()
    if len(username) < 4:
        return False, "Username must be at least 4 characters long."
    if not re.fullmatch(r"[A-Za-z0-9_]+", username):
        return False, "Username can contain only letters, numbers, and underscore."
    return True, ""


def validate_password(password):
    if len(password) < 8:
        return False, "Password must be at least 8 characters long."
    if " " in password:
        return False, "Password cannot contain spaces."
    if not re.search(r"[A-Z]", password):
        return False, "Password must contain at least one uppercase letter."
    if not re.search(r"[a-z]", password):
        return False, "Password must contain at least one lowercase letter."
    if not re.search(r"[0-9]", password):
        return False, "Password must contain at least one number."
    return True, ""


# ---------------- ADD STUDENT ----------------
def add_student(username, password, name):
    username = username.strip()
    name = name.strip()

    for is_valid, message in (
        validate_name(name),
        validate_username(username),
        validate_password(password),
    ):
        if not is_valid:
            return False, message

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1 FROM users
        WHERE LOWER(username) = LOWER(%s)
    """, (username,))

    if cur.fetchone():
        cur.close()
        conn.close()
        return False, "Username already exists."

    password_hash = hashlib.sha256(password.encode()).hexdigest()

    cur.execute("""
        INSERT INTO users (name, username, password_hash, role, is_active)
        VALUES (%s, %s, %s, 'student', TRUE)
    """, (name, username, password_hash))

    conn.commit()
    cur.close()
    conn.close()
    return True, "Student added successfully."


# ---------------- GET ALL STUDENTS ----------------
def get_students():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            user_id,
            name,
            username,
            rfid_uid_hash,
            is_active
        FROM users
        WHERE role = 'student'
        ORDER BY name
    """)

    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows


# ---------------- DASHBOARD STATS ----------------
def get_dashboard_stats():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            COUNT(*) FILTER (WHERE role = 'student') AS total_students,
            COUNT(*) FILTER (WHERE role = 'student' AND is_active = TRUE) AS active_students,
            COUNT(*) FILTER (WHERE role = 'student' AND is_active = FALSE) AS disabled_students,
            COUNT(*) FILTER (
                WHERE role = 'student'
                AND rfid_uid_hash IS NOT NULL
                AND rfid_uid_hash <> ''
            ) AS rfid_assigned
        FROM users
    """)
    total_students, active_students, disabled_students, rfid_assigned = cur.fetchone()

    cur.close()
    conn.close()

    return {
        "total_students": total_students,
        "active_students": active_students,
        "disabled_students": disabled_students,
        "rfid_assigned": rfid_assigned,
    }


# ---------------- UPDATE STUDENT ----------------
def update_student(user_id, name):
    is_valid, message = validate_name(name)
    if not is_valid:
        return False, message

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE users
        SET name = %s
        WHERE user_id = %s AND role = 'student'
    """, (name.strip(), user_id))

    conn.commit()
    cur.close()
    conn.close()
    return True, "Student updated successfully."


# ---------------- DELETE STUDENT ----------------
def delete_student(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        DELETE FROM users
        WHERE user_id = %s AND role = 'student'
    """, (user_id,))

    conn.commit()
    cur.close()
    conn.close()


# ---------------- ASSIGN / REASSIGN RFID ----------------
def assign_rfid(user_id, uid_hash):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE users
        SET rfid_uid_hash = %s
        WHERE user_id = %s AND role = 'student'
    """, (uid_hash, user_id))

    conn.commit()
    cur.close()
    conn.close()


# ---------------- ENABLE / DISABLE STUDENT ----------------
def toggle_student(user_id, status):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE users
        SET is_active = %s
        WHERE user_id = %s AND role = 'student'
    """, (status, user_id))

    conn.commit()
    cur.close()
    conn.close()


# ---------------- CHECK STUDENT EXISTS ----------------
def check_student_exists(username):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT user_id, name
        FROM users
        WHERE username = %s AND role = 'student'
    """, (username.strip(),))

    student = cur.fetchone()
    cur.close()
    conn.close()
    return student


# ---------------- RESET STUDENT PASSWORD ----------------
def reset_student_password(username, new_password):
    is_valid, message = validate_password(new_password)
    if not is_valid:
        return False, message

    password_hash = hashlib.sha256(new_password.encode()).hexdigest()

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE users
        SET password_hash = %s
        WHERE username = %s AND role = 'student'
    """, (password_hash, username.strip()))

    conn.commit()
    cur.close()
    conn.close()
    return True, "Password reset successfully."
