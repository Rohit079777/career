import streamlit as st
import hashlib
from backend.admin_logic import (
    add_student, get_students, update_student,
    delete_student, assign_rfid, toggle_student,
    reset_student_password, check_student_exists
)
from backend.rfid_listener import read_rfid
from utils.navigation import go_back


def show():
    with open("assets/css/admin_students.css", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

    st.button("\u2b05 Back", on_click=go_back)
    st.header("\U0001f468\u200d\U0001f393 Student Management")

    # -------- ADD STUDENT --------
    with st.expander("\u2795 Add Student"):
        name = st.text_input("Name")
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.button("Add Student"):
            if not name or not username or not password:
                st.error("All fields are required")
            else:
                success, message = add_student(username, password, name)
                if not success:
                    st.error(message)
                else:
                    st.success(message)
                    st.rerun()

    # -------- RESET PASSWORD --------
    with st.expander("\U0001f510 Reset Student Password (Forgot Password)"):
        reset_username = st.text_input("Student Username")
        if st.button("\U0001f50d Search Student"):
            student = check_student_exists(reset_username)
            if not student:
                st.error("\u274c Student not found")
                st.session_state.reset_student = None
            else:
                st.session_state.reset_student = {
                    "user_id": student[0],
                    "name": student[1],
                    "username": reset_username
                }
                st.success(f"\u2705 Student Found: {student[1]}")

        if "reset_student" in st.session_state and st.session_state.reset_student:
            new_password = st.text_input("New Password", type="password")
            if st.button("Reset Password"):
                if not new_password:
                    st.error("Please enter new password")
                else:
                    success, message = reset_student_password(
                        st.session_state.reset_student["username"],
                        new_password
                    )
                    if not success:
                        st.error(message)
                    else:
                        st.success(message)
                        st.session_state.reset_student = None

    st.divider()

    # -------- STUDENT LIST --------
    students = get_students()
    if not students:
        st.info("No students found")
        return

    for user_id, name, username, rfid, active in students:
        initials = "".join([w[0].upper() for w in name.split()[:2]])

        with st.container(border=True):

            # Top section: avatar, info, and badges
            st.markdown(f"""
            <div style="display:flex; align-items:center; gap:14px; margin-bottom:10px;">
                <div style="
                    width:50px; height:50px; border-radius:50%;
                    background:linear-gradient(135deg,#2ebb76,#1a8f55);
                    display:flex; align-items:center; justify-content:center;
                    color:#fff; font-weight:700; font-size:18px; flex-shrink:0;
                    font-family:'Plus Jakarta Sans',sans-serif;">
                    {initials}
                </div>
                <div>
                    <div style="font-size:16px; font-weight:700; color:#0f3d22;
                                font-family:'Plus Jakarta Sans',sans-serif; line-height:1.2;">
                        {name}
                    </div>
                    <div style="font-size:13px; color:#5a9e78;
                                font-family:'Plus Jakarta Sans',sans-serif;">
                        @{username}
                    </div>
                </div>
            </div>

            <div style="display:flex; gap:8px; margin-bottom:12px; flex-wrap:wrap;">
                <span style="padding:4px 13px; border-radius:20px; font-size:12px;
                    font-weight:600; font-family:'Plus Jakarta Sans',sans-serif;
                    background:{'#d4f5e4' if active else '#fde8e8'};
                    color:{'#1a6e4a' if active else '#b91c1c'};">
                    {'\u2705 Active' if active else '\U0001f6ab Disabled'}
                </span>
                <span style="padding:4px 13px; border-radius:20px; font-size:12px;
                    font-weight:600; font-family:'Plus Jakarta Sans',sans-serif;
                    background:{'#dceeff' if rfid else '#f0f0f0'};
                    color:{'#1560a8' if rfid else '#777'};">
                    {'\U0001f511 RFID Assigned' if rfid else '\U0001f4f5 RFID Not Assigned'}
                </span>
            </div>

            <hr style="border:none; border-top:1px solid #dff0e8; margin:0 0 10px 0;"/>
            """, unsafe_allow_html=True)

            # Bottom section: all actions in one row
            c_name, c_upd, c_rfid, c_tog, c_del = st.columns([1.6, 0.85, 1.05, 1.05, 0.85])

            with c_name:
                new_name = st.text_input(
                    "n", value=name,
                    key=f"name_{user_id}",
                    label_visibility="collapsed",
                    placeholder="Edit name..."
                )
            with c_upd:
                if st.button("\u270f\ufe0f Update", key=f"upd_{user_id}"):
                    success, message = update_student(user_id, new_name)
                    if not success:
                        st.error(message)
                    else:
                        st.success(message)
                        st.rerun()
            with c_rfid:
                if st.button("\U0001f4e1 Assign RFID", key=f"rfid_{user_id}"):
                    st.info("Scan RFID card now...")
                    scan = read_rfid()
                    uid = scan["uid"]
                    if uid:
                        uid_hash = hashlib.sha256(uid.encode()).hexdigest()
                        assign_rfid(user_id, uid_hash)
                        st.success(f"RFID Assigned: {uid}")
                        st.rerun()
                    else:
                        st.error(scan["error"] or "RFID scan failed.")
            with c_tog:
                if st.button(
                    "\U0001f534 Disable" if active else "\U0001f7e2 Enable",
                    key=f"tog_{user_id}"
                ):
                    toggle_student(user_id, not active)
                    st.success("Status Updated")
                    st.rerun()
            with c_del:
                if st.button("\U0001f5d1\ufe0f Delete", key=f"del_{user_id}"):
                    delete_student(user_id)
                    st.warning("Student deleted")
                    st.rerun()
