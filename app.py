import streamlit as st

st.set_page_config(page_title="Multi-Calculator", page_icon="🧮")
st.title("🧮 Multi-Calculator")
st.write("Enter two numbers below to calculate everything at once.")

col1, col2 = st.columns(2)
with col1:
    a = st.number_input("Number A", value=10.0)
with col2:
    b = st.number_input("Number B", value=5.0)

if st.button("Calculate All", type="primary"):
    st.subheader("Results")
    st.write(f"**Addition (A + B):** {a + b}")
    st.write(f"**Subtraction (A - B):** {a - b}")
    st.write(f"**Multiplication (A × B):** {a * b}")
    if b != 0:
        st.write(f"**Division (A ÷ B):** {round(a / b, 4)}")
        st.write(f"**Percentage (A of B):** {round((a / b) * 100, 2)}%")
    else:
        st.write("**Division / Percentage:** Cannot divide by 0")
    st.write(f"**Power (A ^ B):** {round(a ** b, 4)}")
