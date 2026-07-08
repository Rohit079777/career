import time

import streamlit as st

from backend.auth import verify_user, verify_user_by_rfid
from backend.rfid_listener import RFIDReader
from backend.utils import hash_text


def show():
    if st.query_params.get("logout") == "1":
        st.query_params.clear()
        st.rerun()

    with open("assets/css/login.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

    st.markdown('<div class="title">CareerPath AI</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">AI-Powered Career Guidance System</div>', unsafe_allow_html=True)

    username = st.text_input("Username", key="login_user", placeholder="Username")
    password = st.text_input("Password", type="password", key="login_pass", placeholder="Password")

    if st.button("Login", key="login_btn", use_container_width=True):
        if not username.strip() and not password.strip():
            st.warning("Please enter username and password.")
            return

        if not username.strip():
            st.warning("Username cannot be empty.")
            return

        if not password.strip():
            st.warning("Password cannot be empty.")
            return

        user = verify_user(username.strip(), password.strip())

        if user:
            user_id, role, is_active = user

            if not is_active:
                st.error("Account disabled. Contact admin.")
                return

            st.session_state.logged_in = True
            st.session_state.user_id = user_id
            st.session_state.role = role
            st.session_state.history = []
            st.session_state.page = "admin_dashboard" if role == "admin" else "home"
            st.rerun()

        st.error("Invalid username or password")

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    if st.button("Login with RFID Card", key="rfid_btn", use_container_width=True):
        st.info("Please tap your RFID card...")
        reader = RFIDReader()

        try:
            reader.open()
            scan = reader.read_and_validate(timeout=15)
            uid = scan["uid"]

            if not uid:
                st.error(scan["error"])
                return

            uid_hash = hash_text(uid)
            user = verify_user_by_rfid(uid_hash)

            if user:
                user_id, role, is_active = user

                if not is_active:
                    reader.send_feedback("DENIED")
                    time.sleep(1.0)
                    st.error("Account disabled.")
                    return

                reader.send_feedback("GRANTED")
                time.sleep(1.0)
                st.session_state.history = []
                st.session_state.logged_in = True
                st.session_state.user_id = user_id
                st.session_state.role = role
                st.session_state.page = "admin_dashboard" if role == "admin" else "home"
                st.rerun()

            reader.send_feedback("DENIED")
            time.sleep(1.0)
            st.error("RFID not registered.")
        except PermissionError:
            st.error(f"Could not open {reader.port}. Close Arduino IDE and try again.")
        except Exception as exc:
            st.error(f"RFID error on {reader.port}: {exc}")
        finally:
            reader.close()
