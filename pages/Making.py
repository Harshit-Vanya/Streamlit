import streamlit as st
from pages.Info import hside

hside()

field_width = 500
st.image("image/ChatGPT Image Oct 4, 2025, 06_35_46 PM.png",width=300)
st.write(f"Welcome **{st.session_state['name']}**, let's make chai !!!")

st.markdown("### Ingredients")
st.markdown("###### Select Base")
col1,col2 = st.columns(2)

with col1:
    st.image("https://images.pexels.com/photos/8330391/pexels-photo-8330391.jpeg",width=100)
    water = st.checkbox("Water")
    milk = False
    
with col2:
    st.image("https://images.pexels.com/photos/193034/pexels-photo-193034.jpeg",width=100)
    milk = st.checkbox("Milk")
    water = False
flavours = ["Select Base"]
if milk:
    st.session_state["base"] = "Milk"
    flavours = ["Regular","Cardamom","Rose","Ginger","Vanila","Chocolate","Coconut"]
elif water:
    st.session_state["base"] = "Water"
    flavours = ["Regular","Lemon","Lemon-mint","Honey","Honey-Ginger"]

st.session_state["flavour"] = st.selectbox("Select Flavour",flavours)
sugar_tsp = st.slider("Sugar Cubes",0,5,2)
st.write(f"Selected sugar level : {sugar_tsp}")

st.session_state["size"] = st.segmented_control("Select Size",options=["Small","Medium","Large"])

st.session_state["cups"] = st.number_input("Number of Cups",1,10)

change = st.button("Payment ->")
if change:
    st.switch_page("pages/Payment.py")