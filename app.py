# import streamlit as st
# from openai import OpenAI
# import json
# import os

# # ---------------- CONFIG ----------------
# st.set_page_config(page_title="AI Financial Advisor", layout="centered")

# # ---------------- LOAD USERS ----------------
# if os.path.exists("users.json"):
#     with open("users.json", "r") as f:
#         users = json.load(f)
# else:
#     users = {}

# # ---------------- AUTH FUNCTIONS ----------------
# def signup_user(username, password):
#     if username in users:
#         return False, "User already exists"
    
#     users[username] = {
#         "password": password,
#         "profile": {}
#     }

#     with open("users.json", "w") as f:
#         json.dump(users, f)

#     return True, "Signup successful"

# # def login_user(username, password):
# #     return username in users and users[username]["password"] == password

# def login_user(username, password):
#     if username not in users:
#         return False
    
#     user_data = users[username]

#     # If old format (string)
#     if isinstance(user_data, str):
#         return user_data == password

#     # New format (dict)
#     return user_data["password"] == password

# # ---------------- SESSION STATE ----------------
# if "logged_in" not in st.session_state:
#     st.session_state.logged_in = False

# if "username" not in st.session_state:
#     st.session_state.username = ""

# if "messages" not in st.session_state:
#     st.session_state.messages = []

# if "user_data" not in st.session_state:
#     st.session_state.user_data = None

# if "chat_started" not in st.session_state:
#     st.session_state.chat_started = False

# # ---------------- LOGIN PAGE ----------------
# def login_page():
#     st.title("🔐 Login / Signup")

#     option = st.radio("Select Option", ["Login", "Signup"])

#     username = st.text_input("Username")
#     password = st.text_input("Password", type="password")

#     if option == "Login":
#         if st.button("Login"):
#             if login_user(username, password):
#                 st.session_state.logged_in = True
#                 st.session_state.username = username
#                 st.success("Login successful!")
#                 st.rerun()
#             else:
#                 st.error("Invalid credentials")

#     else:
#         if st.button("Signup"):
#             success, msg = signup_user(username, password)
#             if success:
#                 st.success(msg)
#             else:
#                 st.error(msg)

# # ---------------- AUTH CHECK ----------------
# if not st.session_state.logged_in:
#     login_page()
#     st.stop()

# # ---------------- OPENROUTER ----------------
# client = OpenAI(
#     base_url="https://openrouter.ai/api/v1",
#     api_key=os.getenv("api_key")
# )

# # ---------------- SCHEME DATABASE ----------------
# schemes = [
#     {
#         "name": "PM Jan Dhan Yojana",
#         "eligibility": "Low income individuals without bank account",
#         "benefit": "Zero balance account, insurance benefits"
#     },
#     {
#         "name": "PM Kisan Samman Nidhi",
#         "eligibility": "Small and marginal farmers",
#         "benefit": "₹6000 per year income support"
#     },
#     {
#         "name": "Mudra Loan",
#         "eligibility": "Small business owners",
#         "benefit": "Loans up to ₹10 lakh"
#     },
#     {
#         "name": "Atal Pension Yojana",
#         "eligibility": "Unorganized sector workers",
#         "benefit": "Guaranteed pension after 60"
#     }
# ]

# # ---------------- AI FUNCTIONS ----------------
# def get_ai_response(user_input):
#     data = st.session_state.user_data

#     prompt = f"""
#     You are a financial assistant for rural India.

#     USER PROFILE:
#     Income: {data['income']}
#     Expenses: {data['expenses']}
#     Occupation: {data['occupation']}

#     USER QUESTION:
#     {user_input}

#     RULES:
#     - Give simple financial advice
#     - DO NOT recommend government schemes unless explicitly asked
#     - Keep answers short and practical

#     OUTPUT:
#     Bullet points only
#     """

#     try:
#         response = client.chat.completions.create(
#             model="openai/gpt-3.5-turbo",
#             messages=[{"role": "user", "content": prompt}]
#         )
#         return response.choices[0].message.content
#     except:
#         return "AI service not available."

# def get_scheme_response():
#     data = st.session_state.user_data

#     scheme_text = "\n".join([
#         f"{s['name']} | Eligibility: {s['eligibility']} | Benefit: {s['benefit']}"
#         for s in schemes
#     ])

#     prompt = f"""
#     USER PROFILE:
#     Income: {data['income']}
#     Expenses: {data['expenses']}
#     Occupation: {data['occupation']}

#     AVAILABLE SCHEMES:
#     {scheme_text}

#     Recommend best 2-3 schemes and explain why they are suitable.
#     Use simple language.
#     """

#     try:
#         response = client.chat.completions.create(
#             model="openai/gpt-3.5-turbo",
#             messages=[{"role": "user", "content": prompt}]
#         )
#         return response.choices[0].message.content
#     except:
#         return "Could not fetch scheme recommendations."

# # ---------------- MAIN APP ----------------
# st.title("💰 AI Financial Advisor for Rural India")
# st.write(f"👤 Logged in as: {st.session_state.username}")

# # Logout
# if st.button("Logout"):
#     st.session_state.logged_in = False
#     st.session_state.username = ""
#     st.session_state.chat_started = False
#     st.session_state.messages = []
#     st.rerun()

# # ---------------- STEP 1: INPUT ----------------
# if not st.session_state.chat_started:

#     st.subheader("Enter Your Details")

#     # Load saved profile
#     saved_profile = users.get(st.session_state.username, {}).get("profile", {})

#     income = st.number_input("Monthly Income (₹)", value=saved_profile.get("income", 0))
#     expenses = st.number_input("Monthly Expenses (₹)", value=saved_profile.get("expenses", 0))

#     occupation_list = ["Farmer", "Small Business", "Student", "Other"]
#     default_occ = saved_profile.get("occupation", "Farmer")

#     occupation = st.selectbox(
#         "Occupation",
#         occupation_list,
#         index=occupation_list.index(default_occ) if default_occ in occupation_list else 0
#     )

#     if st.button("Start AI Analysis"):

#         st.session_state.user_data = {
#             "income": income,
#             "expenses": expenses,
#             "occupation": occupation
#         }

#         st.session_state.chat_started = True

#         # Save profile
#         users[st.session_state.username]["profile"] = {
#             "income": income,
#             "expenses": expenses,
#             "occupation": occupation
#         }

#         with open("users.json", "w") as f:
#             json.dump(users, f)

#         savings = income - expenses

#         scheme_response = get_scheme_response()

#         initial_message = f"""
# 📊 Monthly Savings: ₹{savings}

# 💡 Basic Advice:
# - Try to save at least 20% of your income
# - Build an emergency fund (3–6 months expenses)

# 🏛️ Recommended Government Schemes:
# {scheme_response}

# 🤖 You can now ask me anything about your finances.
# """

#         st.session_state.messages = [{
#             "role": "assistant",
#             "content": initial_message
#         }]

#         st.rerun()

# # ---------------- STEP 2: CHAT ----------------
# else:

#     st.subheader("💬 Chat with AI Advisor")

#     for msg in st.session_state.messages:
#         with st.chat_message(msg["role"]):
#             st.markdown(msg["content"])

#     user_input = st.chat_input("Ask a question...")

#     if user_input:
#         st.session_state.messages.append({"role": "user", "content": user_input})

#         with st.chat_message("user"):
#             st.markdown(user_input)

#         if any(word in user_input.lower() for word in ["scheme", "government", "yojana", "benefit"]):
#             reply = get_scheme_response()
#         else:
#             reply = get_ai_response(user_input)

#         st.session_state.messages.append({"role": "assistant", "content": reply})

#         with st.chat_message("assistant"):
#             st.markdown(reply)










import streamlit as st
from openai import OpenAI
import json
import os

# ---------------- CONFIG ----------------
st.set_page_config(page_title="AI Financial Advisor", layout="centered")

# ---------------- LOAD USERS ----------------
if os.path.exists("users.json"):
    with open("users.json", "r") as f:
        users = json.load(f)
else:
    users = {}

# ---------------- AUTH FUNCTIONS ----------------
def signup_user(username, password):
    if username in users:
        return False, "User already exists"
    
    users[username] = {
        "password": password,
        "profile": {}
    }

    with open("users.json", "w") as f:
        json.dump(users, f)

    return True, "Signup successful"

def login_user(username, password):
    if username not in users:
        return False
    
    user_data = users[username]

    # handle old format (string)
    if isinstance(user_data, str):
        return user_data == password

    return user_data["password"] == password

# ---------------- SESSION STATE ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

if "messages" not in st.session_state:
    st.session_state.messages = []

if "user_data" not in st.session_state:
    st.session_state.user_data = None

if "chat_started" not in st.session_state:
    st.session_state.chat_started = False

# ---------------- LOGIN PAGE ----------------
def login_page():
    st.title("🔐 Login / Signup")

    option = st.radio("Select Option", ["Login", "Signup"])

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if option == "Login":
        if st.button("Login"):
            if login_user(username, password):
                st.session_state.logged_in = True
                st.session_state.username = username
                st.success("Login successful!")
                st.rerun()
            else:
                st.error("Invalid credentials")

    else:
        if st.button("Signup"):
            success, msg = signup_user(username, password)
            if success:
                st.success(msg)
            else:
                st.error(msg)

# ---------------- AUTH CHECK ----------------
if not st.session_state.logged_in:
    login_page()
    st.stop()

# ---------------- OPENROUTER ----------------
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("api_key")
)

# ---------------- SCHEME DATABASE ----------------
schemes = [
    {"name": "PM Jan Dhan Yojana", "eligibility": "Low income individuals", "benefit": "Zero balance account"},
    {"name": "PM Kisan Samman Nidhi", "eligibility": "Farmers", "benefit": "₹6000/year support"},
    {"name": "Mudra Loan", "eligibility": "Small business owners", "benefit": "Loans up to ₹10 lakh"},
    {"name": "Atal Pension Yojana", "eligibility": "Unorganized workers", "benefit": "Guaranteed pension"}
]

# ---------------- AI SMART FUNCTION ----------------
def get_ai_smart_response(user_input):
    data = st.session_state.user_data

    scheme_text = "\n".join([
        f"{s['name']} | Eligibility: {s['eligibility']} | Benefit: {s['benefit']}"
        for s in schemes
    ])

    prompt = f"""
    You are a financial assistant for rural India.

    USER PROFILE:
    Income: {data['income']}
    Expenses: {data['expenses']}
    Occupation: {data['occupation']}

    AVAILABLE SCHEMES:
    {scheme_text}

    USER QUERY:
    {user_input}

    STRICT RULES:
    - Answer ONLY what is asked
    - Do NOT add extra info
    - Do NOT recommend schemes unless asked
    - If one scheme is asked → explain ONLY that
    - If schemes asked → give only 2-3
    - If advice asked → give only advice
    - Keep it short

    OUTPUT:
    Direct answer only
    """

    try:
        response = client.chat.completions.create(
            model="openai/gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    except:
        return "AI error"

# ---------------- INITIAL SCHEME RESPONSE ----------------
def get_initial_scheme_response():
    data = st.session_state.user_data

    scheme_text = "\n".join([
        f"{s['name']} | Eligibility: {s['eligibility']} | Benefit: {s['benefit']}"
        for s in schemes
    ])

    prompt = f"""
    USER PROFILE:
    Income: {data['income']}
    Expenses: {data['expenses']}
    Occupation: {data['occupation']}

    SCHEMES:
    {scheme_text}

    Recommend top 2-3 schemes with reason.
    Keep it simple.
    """

    try:
        response = client.chat.completions.create(
            model="openai/gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    except:
        return "Could not fetch schemes"

# ---------------- MAIN APP ----------------
st.title("💰 AI Financial Advisor")
st.write(f"👤 Logged in as: {st.session_state.username}")

# Logout
if st.button("Logout"):
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.session_state.chat_started = False
    st.session_state.messages = []
    st.rerun()

# ---------------- INPUT ----------------
if not st.session_state.chat_started:

    saved_profile = users.get(st.session_state.username, {}).get("profile", {})

    income = st.number_input("Income", value=saved_profile.get("income", 0))
    expenses = st.number_input("Expenses", value=saved_profile.get("expenses", 0))

    occupation_list = ["Farmer", "Small Business", "Student", "Other"]
    default_occ = saved_profile.get("occupation", "Farmer")

    occupation = st.selectbox(
        "Occupation",
        occupation_list,
        index=occupation_list.index(default_occ) if default_occ in occupation_list else 0
    )

    if st.button("Start Analysis"):

        st.session_state.user_data = {
            "income": income,
            "expenses": expenses,
            "occupation": occupation
        }

        st.session_state.chat_started = True

        # save profile
        users[st.session_state.username]["profile"] = st.session_state.user_data
        with open("users.json", "w") as f:
            json.dump(users, f)

        savings = income - expenses
        scheme_response = get_initial_scheme_response()

        st.session_state.messages = [{
            "role": "assistant",
            "content": f"""
📊 Savings: ₹{savings}

💡 Basic Advice:
- Save at least 20%
- Build emergency fund

🏛️ Schemes:
{scheme_response}

Ask me anything.
"""
        }]

        st.rerun()

# ---------------- CHAT ----------------
else:

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_input = st.chat_input("Ask something...")

    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})

        with st.chat_message("user"):
            st.markdown(user_input)

        reply = get_ai_smart_response(user_input)

        st.session_state.messages.append({"role": "assistant", "content": reply})

        with st.chat_message("assistant"):
            st.markdown(reply)