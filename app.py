
import streamlit as st
import secrets
import string
import password_analyzer

# Page configuration
st.set_page_config(
    page_title="Password Strength Analyzer",
    page_icon="🔐",
    layout="centered"
)

# Application title
st.title("🔐 Password Strength Analyzer")
st.markdown("""
This tool evaluates password security based on length, character diversity,
common password detection, and predictable patterns.

It also provides suggestions and generates random passwords
to help users improve their password security.
""")

st.write(
    "Analyze your password security "
    "and get suggestions to improve it."
)

st.divider()

show_password = st.checkbox("Show Password")

if show_password:
    password = st.text_input("Enter your password", type="default")
else:
    password = st.text_input("Enter your password", type="password")


# Analyze button
if st.button("Analyze Password"):

    if not password:
        st.warning("Please enter a password before analyzing.")

    else:
        # Get analysis from password_analyzer.py
        score, strength, is_common, has_pattern, has_repeated = (
            password_analyzer.analyze_password(password)
        )

        # Additional checks for the Streamlit interface
        has_spaces = " " in password
        length_ok = len(password) >= 12
        upper_ok = any(c.isupper() for c in password)
        lower_ok = any(c.islower() for c in password)
        number_ok = any(c.isdigit() for c in password)
        special_ok = any(c in string.punctuation for c in password)

        # Display report
        st.divider()
        st.subheader("📊 Password Security Report")

        st.write("Password Length:", len(password))
        st.write("Security Score:", score, "/ 6")
        st.progress(score / 6)

        if strength == "STRONG":
            st.success("Your password meets our basic strength checks!")
        elif strength == "MEDIUM":
            st.warning("Your password needs improvement")
        else:
            st.error("Your password is weak. Improve it!")

        # Security checks
        st.subheader("🔍 Security Checks")

        if has_spaces:
            st.warning("Your password contains spaces. Make sure they are intentional.")
        else:
            st.success("No spaces detected.")

        checks = {
            "Minimum 12 characters": length_ok,
            "Uppercase letters": upper_ok,
            "Lowercase letters": lower_ok,
            "Numbers": number_ok,
            "Special characters": special_ok,
            "Not a common password": not is_common,
            "No predictable sequences": not has_pattern,
            "No three consecutive repeated characters": not has_repeated
        }

        for name, passed in checks.items():
            if passed:
                st.write("✅", name)
            else:
                st.write("❌", name)

        # Improvement suggestions
        st.subheader("💡 Improvement Suggestions")

        suggestions = []

        if len(password) < 12:
            suggestions.append("Use a longer password, preferably 12 or more characters.")

        if not upper_ok:
            suggestions.append("Add uppercase letters.")

        if not lower_ok:
            suggestions.append("Add lowercase letters.")

        if not number_ok:
            suggestions.append("Include numbers.")

        if not special_ok:
            suggestions.append("Include special characters.")

        if is_common:
            suggestions.append("Avoid commonly used passwords.")

        if has_pattern:
            suggestions.append("Avoid predictable sequences.")

        if has_repeated:
            suggestions.append("Avoid long repeated character sequences.")

        if suggestions:
            for suggestion in suggestions:
                st.write("•", suggestion)
        else:
            st.success("No basic improvements detected!")

st.divider()

st.caption(
    "Password Strength Analyzer | Cyber Security Internship Project"
)
st.subheader("Generate a Strong Password")

if st.button("Generate Password"):
    characters = string.ascii_letters + string.digits + string.punctuation
    generated_password = ''.join(
        secrets.choice(characters) for _ in range(16)
    )

    st.code(generated_password)
st.button(
    "Copy Password",
    on_click=lambda: st.write("Password displayed above. Select and copy it.")
)
st.subheader("Password Security Tips")

st.markdown("""
- Use at least 12 characters.
- Include uppercase and lowercase letters.
- Include numbers and special characters.
- Avoid your name, birthday, or personal information.
- Never reuse the same password across multiple accounts.
- Avoid common words and predictable patterns.
- Consider using a trusted password manager.
""")

