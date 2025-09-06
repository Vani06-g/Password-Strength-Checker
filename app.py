import streamlit as st
import re
import random
import string
import json

# Load Lottie animation

def load_lottie(filepath):
    try:
        with open(filepath, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return None

# Password Strength Evaluation

def evaluate_password(password):
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("🔸 Use at least 8 characters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("🔸 Add uppercase letters.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("🔸 Add lowercase letters.")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("🔸 Include digits.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("🔸 Use special characters.")

    levels = ["🟥 Very Weak", "🟧 Weak", "🟨 Medium", "🟩 Strong", "🟦 Very Strong"]
    score = min(score, len(levels) - 1)  # Prevent IndexError
    return levels[score], feedback


# Password Generator

def generate_password(strength):
    if strength == "Weak":
        chars = string.ascii_lowercase
        length = 6
    elif strength == "Medium":
        chars = string.ascii_letters + string.digits
        length = 10
    else:  # Strong
        chars = string.ascii_letters + string.digits + "!@#$%^&*()"
        length = 14
    return ''.join(random.choice(chars) for _ in range(length))


# Streamlit UI

st.set_page_config(page_title="Password Strength Checker", page_icon="🔐", layout="centered")

st.markdown("<h1 style='text-align: center; color: #ff4b4b;'>🔐 Password Strength Checker</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'>Type or generate a password to see how secure it is.</p>", unsafe_allow_html=True)

# Password input
password = st.text_input("Enter your password", type="password")

# Generator buttons
st.markdown("### 🔧 Generate a Password")
col1, col2, col3 = st.columns(3)
with col1:
    if st.button("Weak"):
        password = generate_password("Weak")
with col2:
    if st.button("Medium"):
        password = generate_password("Medium")
with col3:
    if st.button("Strong"):
        password = generate_password("Strong")

# Evaluation
if password:
    strength, tips = evaluate_password(password)
    st.markdown(f"<h3 style='color: green;'>Strength: {strength}</h3>", unsafe_allow_html=True)

    if tips:
        st.markdown("### 💡 Suggestions:")
        for tip in tips:
            st.markdown(f"- {tip}")
    else:
        st.success("Your password looks strong!")
        animation = load_lottie("assets/celebration.json")
        if animation:
            st.markdown("### 🎉 Great job!")
            st.lottie(animation, height=200)
else:
    st.info("Start typing or generate a password to evaluate its strength.")