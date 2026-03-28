import streamlit as st
import json
import pandas as pd

# ---------------- INIT MEMORY ----------------
if "memory" not in st.session_state:
    st.session_state.memory = []

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="AI Jira Agent", page_icon="🤖", layout="wide")

# ---------------- STYLING ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a, #1e293b);
    color: white;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #020617;
}

/* Inputs */
.stTextInput input {
    background-color: #1e293b;
    color: white;
    border-radius: 10px;
}

/* Labels */
label {
    color: #e2e8f0 !important;
}

/* Button */
.stButton button {
    background: linear-gradient(90deg, #2563eb, #3b82f6);
    color: white;
    border-radius: 10px;
    padding: 12px 24px;
    font-size: 16px;
}

/* Cards */
.card {
    background: rgba(30, 41, 59, 0.85);
    padding: 25px;
    border-radius: 15px;
    backdrop-filter: blur(10px);
    box-shadow: 0 8px 30px rgba(0,0,0,0.3);
    margin-bottom: 20px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.title("🤖 AI Jira Agent")
st.caption("Smart AI-powered ticket system (No API needed)")

# ---------------- SIDEBAR ----------------
st.sidebar.title("📊 Dashboard")
st.sidebar.metric("Total Tickets", len(st.session_state.memory))

# ---------------- SMART AI FUNCTION ----------------
def generate_ticket(issue):
    issue_lower = issue.lower()

    bug_keywords = ["error", "fail", "not working", "crash", "issue", "bug", "unable"]
    improvement_keywords = ["slow", "delay", "optimize", "performance", "improve"]
    task_keywords = ["add", "create", "build", "implement", "setup"]

    bug_score = sum(word in issue_lower for word in bug_keywords)
    improvement_score = sum(word in issue_lower for word in improvement_keywords)
    task_score = sum(word in issue_lower for word in task_keywords)

    # Type decision
    if bug_score >= improvement_score and bug_score >= task_score:
        issue_type = "Bug"
    elif improvement_score >= bug_score and improvement_score >= task_score:
        issue_type = "Improvement"
    else:
        issue_type = "Task"

    # Priority decision
    if any(word in issue_lower for word in ["urgent", "critical", "asap"]):
        priority = "High"
    elif bug_score >= 2:
        priority = "High"
    elif improvement_score >= 1:
        priority = "Medium"
    else:
        priority = "Low"

    # Description
    description = f"""
User reported: "{issue}"

Analysis:
- Type: {issue_type}
- Priority: {priority}

Recommended action: Investigate and resolve accordingly.
"""

    return {
        "title": issue.capitalize(),
        "description": description.strip(),
        "priority": priority,
        "type": issue_type
    }

# ---------------- DASHBOARD ----------------
st.markdown("## 📊 Analytics Dashboard")

if len(st.session_state.memory) > 0:
    df = pd.DataFrame(st.session_state.memory)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Issue Types")
        st.bar_chart(df["type"].value_counts())

    with col2:
        st.markdown("### Priority Levels")
        st.bar_chart(df["priority"].value_counts())
else:
    st.info("No tickets yet. Create one below 👇")

# ---------------- INPUT ----------------
st.markdown("## 📝 Create New Ticket")

user_input = st.text_input("", placeholder="e.g. login not working urgent")

# ---------------- BUTTON ----------------
if st.button("🚀 Generate Ticket"):

    if user_input:

        data = generate_ticket(user_input)
        st.session_state.memory.append(data)

        # ---------------- TICKET ----------------
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("🎟️ Ticket Details")

        st.write("**Title:**", data["title"])
        st.write("**Description:**", data["description"])
        st.write("**Priority:**", data["priority"])
        st.write("**Type:**", data["type"])

        st.markdown('</div>', unsafe_allow_html=True)

        # ---------------- INSIGHTS ----------------
        issue_types = [item["type"] for item in st.session_state.memory]
        count = issue_types.count(data["type"])

        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("🧠 Insights")

        st.write(f"This issue type appeared **{count} times**")

        if count > 1:
            st.warning("⚠️ Recurring issue detected!")
            st.error("🔥 Priority escalated to HIGH")

        st.markdown('</div>', unsafe_allow_html=True)

        # ---------------- ASSIGNMENT ----------------
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("📌 Assignment")

        if data["type"] == "Bug":
            st.success("Backend Team")
        elif data["type"] == "Improvement":
            st.success("Product Team")
        else:
            st.success("General Team")

        st.markdown('</div>', unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("---")
st.caption("Built with ❤️ | AI Agent System")