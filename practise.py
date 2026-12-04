import streamlit as st
st.title("my first python calculator")

num = st.number_input("enter your num:")
num2 = st.number_input("enter your second num:")

if st.button("Calculate"):
    st.write("Addition=",num + num2)
    st.write("Subtraction=",num - num2)
    st.write("Multiplication=",num * num)
    st.write("Power=",num ** num)

    if num != 0:
        st.write("Division=",num / num2)
        st.write("Remainder=",num % num2)
    else:
        st.error("cannot divide by zero!")



