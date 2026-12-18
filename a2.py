from enum import nonmember

import streamlit as st
st.title("simple calculator ")
num1=st.number_input("Enter first number")
num2=st.number_input("Enter second number")
operation = st.selectbox(
    "Select operation",
    ["add","sub","mul","div"])
if st.button("Calculate"):
    if operation=="add":
        result = num1+num2
    elif operation=="sub":
        result = num1-num2
    elif operation=="mul":
        result = num1*num2
    elif operation=="div":
        result = num1/num2
    elif operation=="%":
        result = num1/num2
    else:
        st.error("Please enter a valid operation")
        result=none
    if result is not None:
        st.success(result)
    else:
        st.error("Please enter a valid operation")