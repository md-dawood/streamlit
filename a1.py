import streamlit as st
st.title("Loan Approval App")
nm=st.text_input("Enter Your Name")
age=st.number_input("Enter Your Age",min_value=18,max_value=60)
credit_score=st.slider("Credit Score",min_value=0,max_value=1000,value=650)
occupation=st.selectbox("Occupation",options=["salaried","Self Employeed","Student"])
if st.button("Check"):
    if nm == "":
        st.warning("Please enter your name")
    elif (age>=18 and credit_score>=650) and occupation!="Student" :
        st.success("Congratluations!! You can Apply for it")

    else:
        st.error("Sorry!! You are not Eligible")