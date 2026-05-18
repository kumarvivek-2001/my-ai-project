import streamlit as st

st.set_page_config(page_title="ZeroSkill Earn AI")

st.title("💰 ZeroSkill Earn AI")
st.subheader("Helping anyone earn money easily")

# 🌍 Language selector
language = st.selectbox("Select Language / Bhasha chuno", ["Hinglish", "English"])

st.write("Supports low-skill + skilled users")
st.write("Example: I am student / I have no skill / I am doctor")

user_input = st.text_area("Apni situation likho")

def generate_response(text, lang):
    text = text.lower()

    # ================= HINGLISH =================
    if lang == "Hinglish":

        if "no skill" in text or "kuch nahi" in text:
            return """👉 Simple earning options:

1. Delivery job (Swiggy / Zomato)
   - App download karo
   - ID upload karo
   - Apply karo
   - Earn ₹400–₹800/day

2. Local helper kaam
   - Shop / hotel me pucho
   - Direct bolo: “helper kaam chahiye”
   - Earn ₹300–₹600/day

3. Warehouse job
   - Amazon / Flipkart apply karo
   - Earn ₹400–₹700/day

📌 Tip:
Nearby area me search karo
"""

        elif "student" in text:
            return """👉 Student options:

1. Tuition
2. Part-time job
3. Freelancing

Earn ₹200–₹500/day
"""

        elif "doctor" in text:
            return """👉 You are a skilled professional (Doctor):

1. Hospital jobs
   - Apply in nearby hospitals
   - Earn ₹1000+ per day

2. Private clinic
   - Start small practice

3. Online consultation
   - Use platforms like Practo

📌 Tip:
Use your skill for high income
"""

        else:
            return """👉 Try options:
- Delivery job
- Helper job
- Freelancing

📌 Start small and grow"""

    # ================= ENGLISH =================
    else:

        if "no skill" in text:
            return """👉 Simple earning options:

1. Delivery job (Swiggy / Zomato)
   - Download app
   - Upload ID
   - Apply and start
   - Earn ₹400–₹800/day

2. Local helper work
   - Visit shops nearby
   - Ask for work
   - Earn ₹300–₹600/day

3. Warehouse job
   - Amazon / Flipkart apply
   - Earn ₹400–₹700/day

📌 Tip:
Search in your local area
"""

        elif "student" in text:
            return """👉 Student options:

1. Online tutoring
2. Part-time jobs
3. Freelancing

Earn ₹200–₹500/day
"""

        elif "doctor" in text:
            return """👉 Skilled professional (Doctor):

1. Hospital jobs
   - Apply in hospitals
   - Earn ₹1000+ per day

2. Private practice
   - Start clinic

3. Online consultation
   - Use medical platforms

📌 Tip:
Use your degree for high income
"""

        else:
            return "👉 Try delivery, helper, or freelance work"

# ================= UI ACTION =================
if st.button("Find Work"):
    if user_input:
        st.success(generate_response(user_input, language))

        st.info("📍 Tip: Search in your nearby area")

        st.error("⚠️ Never pay money for job. It may be a scam.")

    else:
        st.warning("Please enter your situation")