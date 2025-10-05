import streamlit as st
from pages.Info import det,hside
import pandas as pd

hside()
if st.session_state["base"]=="Milk":
    prices_flav = {
        "Regular":20,
        "Cardamom":30,
        "Rose":35,
        "Ginger":30,
        "Vanila":40,
        "Chocolate":40,
        "Coconut":50
    }
elif st.session_state["base"]=="Water":
    prices_flav = {
        "Regular":20,
        "Lemon":35,
        "Lemon-mint":40,
        "Honey":40,
        "Honey-Ginger":45
    }
size_price = {
    "Small":0.8,
    "Medium":1,
    "Large":1.2
}

field_width = 300
st.image("image/ChatGPT Image Oct 4, 2025, 06_35_46 PM.png",width=300)
st.markdown("##### Make chai for yourself")
st.markdown("### Payment")
st.markdown("###### Select Method")
col1,col2,col3 = st.columns(3,border=True)

with col1:
    st.image("image/card.png",width=field_width)
    card = st.checkbox("Credit/Debit card")
with col2:
    st.image("image/cash.png",width=field_width)
    cash = st.checkbox("Cash")

with col3:
    st.image("image/upi_icon.png",width=field_width)
    upi = st.checkbox("UPI")

if cash:
    card,upi = False,False
elif card:
    cash,upi = False,False
elif upi:
    cash,card = False,False


if card:
    cvv_col,dox = st.columns(2)
    with cvv_col:
        card_no = st.text_input("Card Number",width=field_width,placeholder="XXXX XXXX XXXX")
        doex = st.text_input("Expiry Date",width=field_width,placeholder="MM/YY")
                
        cvv_no = st.text_input("CVV/CVC",width=field_width,placeholder="XXX")   

    with dox:
        st.container(height=50,border=False)
        if card_no:
            if card_no[0]=="4":
                st.image("image/visa.png",width=field_width)
            elif card_no[0]=="5":
                st.image("image/mscard.png",width=field_width)
            elif card_no[0]=="6":
                st.image("image/rupay.png",width=field_width)
            else:
                pass

if cash:
    st.write("""Please proceed with the cash payment on the
                    cash counter.
                    Thankyou !!!""")

if upi:
    upi_pay_cont = st.container(border=True)
    upi_pay_cont.write("""Please proceed with the payment by scanning the QR code""")

    Qr,details = upi_pay_cont.columns(2,border=True)
    with Qr:
        st.image("image/radaar.jpg",width=300)
    with details:
        with st.expander("UPI ID(s)"):
            st.write("9755106375@ybl")
            st.write("9755106375@fam")
            st.write("9755106375@apl")



st.markdown("### Total Payable Amount")
bill = st.container(border=True)

# Calculations.........

df = pd.DataFrame({"Item":[f"st.session_state['flavour'] Tea with st.session_state['base'] base"],
      "Qty":[st.session_state['cups']],
      "Size":[st.session_state['size']],
      "Price":[prices_flav[st.session_state['flavour']]*(st.session_state['cups']*size_price[st.session_state['size']])],
      },columns=["Item","Qty","Size","Price"])

bill.metric("Total Bill", int(df["Price"][0]))

with bill.expander("See Bill Breakdown"):
    st.table(df)
