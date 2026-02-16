import streamlit as st
import time, datetime
import login
import utils
import pandas as pd

__version__ = "1.0.0"

app_name = utils.get_release_info().get("APPNAME")#
st.set_page_config(page_title=f"{app_name}", layout="wide")

def run():
    if "authenticated" not in st.session_state:
        st.session_state["authenticated"] = False

    if not st.session_state["authenticated"]:
        # splash screen
        splash(4)
        # call login form
        login.do_login()
    else:
        st.title("Welcome aboard! We're excited to have you here.")
        st.write("Let's dive in and make something amazing happen.")
        with st.sidebar:
            st.write(f"{app_name}")
            if st.sidebar.button("Logout"):
                st.session_state["authenticated"] = False
                st.rerun()
            st.divider()
            with st.expander("About"):

                df1 = pd.DataFrame.from_dict(utils.get_release_info(), orient="index")
                df1.columns = ["Value"]
                df1 = df1.reset_index()\
                    .rename(columns={"index": "Info"}).set_index("Info")
                st.write("Application")
                st.write(df1)

                df2 = pd.DataFrame.from_dict(utils.get_modules_info(), orient="index")
                df2.columns = ["Version"]
                df2 = df2.reset_index()\
                    .rename(columns={"index": "Module"}).set_index("Module")
                st.write("Modules")
                st.write(df2)

                st.stop()

# splash screen
def splash(seconds: int):
    # display just once
    if "splash_seen" in st.session_state:
        return
    st.session_state["splash_seen"] = True
    
    placeholder = st.empty()
    with placeholder.container(key="splash", horizontal_alignment="center", vertical_alignment="center"): 
        st.markdown(
            f"""
            <style>
            .st-key-splash {{
                min-height: 80vh;
                animation: fadeout {seconds}s forwards;
            }}
            @keyframes fadeout {{
                0%   {{ opacity: 1; }}
                80%  {{ opacity: 1; }}
                100% {{ opacity: 0; }}
            }}
            </style>
            """,
            unsafe_allow_html=True
        )
        st.image("logo.png")
        time.sleep(seconds)
        placeholder.empty()

if __name__=="__main__":
    run()

    