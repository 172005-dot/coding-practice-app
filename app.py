import streamlit as st
import pandas as pd

# -------------------------
# Simulated Database
# -------------------------
if "submissions" not in st.session_state:
    st.session_state.submissions = []

# -------------------------
# App Title
# -------------------------
st.title("💻 Coding Practice Challenge")
st.write("Welcome! Solve today’s 6 problems and track your rank 🚀")

# -------------------------
# Login (Simple Placeholder for Now)
# -------------------------
st.sidebar.header("Login")
email = st.sidebar.text_input("Enter College Email:")
name = st.sidebar.text_input("Enter Your Name:")

if email and name:
    st.sidebar.success(f"Logged in as {name}")

    # -------------------------
    # Show Questions
    # -------------------------
    st.subheader("📌 Today's Problems")
    problems = [
        {"title": "Two Sum", "level": "Easy", "link": "https://leetcode.com/problems/two-sum/"},
        {"title": "Reverse String", "level": "Easy", "link": "https://leetcode.com/problems/reverse-string/"},
        {"title": "Longest Substring Without Repeating Characters", "level": "Medium", "link": "https://leetcode.com/problems/longest-substring-without-repeating-characters/"},
        {"title": "Valid Parentheses", "level": "Medium", "link": "https://leetcode.com/problems/valid-parentheses/"},
        {"title": "Median of Two Sorted Arrays", "level": "Hard", "link": "https://leetcode.com/problems/median-of-two-sorted-arrays/"},
        {"title": "Word Ladder", "level": "Hard", "link": "https://leetcode.com/problems/word-ladder/"},
    ]

    for p in problems:
        st.markdown(f"**{p['title']}** ({p['level']}) → [Solve Here]({p['link']})")

    # -------------------------
    # Submission Section
    # -------------------------
    st.subheader("📥 Submit Your Proof")
    solution_link = st.text_input("Enter your LeetCode/HackerRank profile link:")

    if st.button("Submit"):
        st.session_state.submissions.append({"name": name, "email": email, "solution": solution_link})
        st.success("Submission recorded ✅")

    # -------------------------
    # Leaderboard
    # -------------------------
    st.subheader("🏆 Leaderboard")
    if st.session_state.submissions:
        df = pd.DataFrame(st.session_state.submissions)
        st.table(df)
    else:
        st.info("No submissions yet.")
