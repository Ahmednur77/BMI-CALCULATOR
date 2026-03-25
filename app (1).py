import streamlit as st

# Title
st.title("🧮 Simple Calculator")

# Function
def calculator(num1, num2, operator):
    if operator == "+":
        return num1 + num2

    elif operator == "-":
        return num1 - num2

    elif operator == "*":
        return num1 * num2

    elif operator == "/":
        if num2 == 0:
            return "Error: Cannot divide by zero!"
        return num1 / num2

    elif operator == "**":
        return num1 ** num2

    elif operator == "%":
        if num2 == 0:
            return "Error: Cannot modulus by zero!"
        return num1 % num2

    else:
        return "Invalid operator"


# Inputs
num1 = st.number_input("Enter first number", value=0.0)
num2 = st.number_input("Enter second number", value=0.0)

operator = st.selectbox(
    "Choose operator",
    ["+", "-", "*", "/", "**", "%"]
)

# Button
if st.button("Calculate"):
    result = calculator(num1, num2, operator)
    st.success(f"Result: {result}")

# Exit message (Streamlit doesn't really exit, but we simulate it)
if st.button("Exit"):
    st.warning("Calculator stopped 👋")
