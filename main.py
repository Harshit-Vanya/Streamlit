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

change = st.button("Get Started ->")
if change:
    st.switch_page("pages/Info.py")