from __future__ import annotations
__version__ = "1.0.0"

import streamlit as st
import utils
import auth 

def do_login():
    cols = st.columns([1, 2, 1])
    with cols[1]:
        st.title("Login")
        release = utils.get_release_info()
        st.write(f"{release.get("APPNAME")} v.{release.get("VERSION")}")

        user = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            print('INFO', 'login.do_login()', f"user {user} logged in.")
            if auth.do_auth(user, password):
                st.session_state["authenticated"] = True
                st.rerun()
            else:
                st.error("Login failed. Try again.")
                st.stop()

