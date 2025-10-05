import streamlit as st

def hside():
    hide_sidebar = """
        <style>
            [data-testid="stSidebar"]{
                display: none;
            }
            [data-testid="stSidebarNav"]{
                display: none;
            }
        </style>
    """
    st.markdown(hide_sidebar,unsafe_allow_html=True)

hside()

field_width = 800
st.image("image/ChatGPT Image Oct 4, 2025, 06_35_46 PM.png",width=300)
st.markdown("##### Make chai for yourself")

st.markdown("### Customer Details")
name = st.text_input("Your Name",width=field_width,value="User")
gender = st.selectbox("Your Gender",["Male","Female","Other"],width=field_width)
email = st.text_input("Your Email",width=field_width,value="N/A")
change = st.button("Proceed ->")
if change:
    st.session_state["name"] = name
    st.session_state["age"] = email
    st.success("Information saved!")
    st.switch_page("pages/Making.py")

