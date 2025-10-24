import streamlit as st
import random

st.title("📝 Quiz App")

# --- QUESTIONS ---
questions = [
    {"question": "What is the capital of Pakistan?",
     "options": ["Karachi","Islamabad","Peshawar","Lahore"],
     "answer":"Islamabad"},
    {"question": "Which planet is called the Red Planet?",
     "options": ["Venus","Earth","Mars","Jupiter"],
     "answer":"Mars"},
    {"question": "Who wrote the national anthem of Pakistan?",
     "options": ["Faiz Ahmed Faiz","Hafeez Jalandhari","Allama Iqbal","Ahmed Faraz"],
     "answer":"Hafeez Jalandhari"},
    {"question": "Which country is called the Land of the Rising Sun?",
     "options": ["Thailand","Japan","China","Korea"],
     "answer":"Japan"},
    {"question": "Who is the founder of Microsoft?",
     "options": ["Steve Jobs","Elon Musk","Mark Zuckerberg","Bill Gates"],
     "answer":"Bill Gates"},
    {"question": "How many continents are there in the world?",
     "options": ["5","6","7","8"],
     "answer":"7"},
    {"question": "Which is the largest desert in the world?",
     "options": ["Sahara","Arabian","Gobi","Kalahari"],
     "answer":"Sahara"},
    {"question": "Which city is known as the City of Lights?",
     "options": ["Karachi","Islamabad","Peshawar","Lahore"],
     "answer":"Karachi"},
    {"question": "Which is the national language of Pakistan?",
     "options": ["Pashto","Punjabi","Urdu","Sindhi"],
     "answer":"Urdu"},
    {"question": "Who is the founder of Pakistan?",
     "options": ["Fatima Jinnah","Sir Syed Ahmed Khan","Allama Iqbal","Quaid-e-Azam"],
     "answer":"Quaid-e-Azam"},
]

# --- SESSION STATE INIT ---
if "q_idx" not in st.session_state:
    st.session_state.q_idx = 0
if "score" not in st.session_state:
    st.session_state.score = 0
if "answered" not in st.session_state:
    st.session_state.answered = False
if "feedback" not in st.session_state:
    st.session_state.feedback = ""
if "shuffled_opts" not in st.session_state:
    st.session_state.shuffled_opts = {}

# --- FUNCTIONS ---
def ensure_shuffled(idx):
    if idx not in st.session_state.shuffled_opts:
        opts = questions[idx]["options"].copy()
        random.shuffle(opts)
        st.session_state.shuffled_opts[idx] = opts

def submit_answer():
    idx = st.session_state.q_idx
    sel_key = f"selected_{idx}"
    selected = st.session_state.get(sel_key, None)
    if selected is None:
        st.session_state.feedback = "⚠️ Please select an option first."
        return
    correct = questions[idx]["answer"]
    if selected == correct:
        st.session_state.score += 1
        st.session_state.feedback = "✅ Correct!"
    else:
        st.session_state.feedback = f"❌ Incorrect! Correct answer: {correct}"
    st.session_state.answered = True

def next_question():
    st.session_state.q_idx += 1
    st.session_state.answered = False
    st.session_state.feedback = ""
    # prepare next question
    if st.session_state.q_idx < len(questions):
        ensure_shuffled(st.session_state.q_idx)

# --- MAIN LOGIC ---
total_q = len(questions)

if st.session_state.q_idx < total_q:
    idx = st.session_state.q_idx
    ensure_shuffled(idx)
    q = questions[idx]
    shuffled = st.session_state.shuffled_opts[idx]

    st.subheader(f"Question {idx+1} of {total_q}")
    st.write(q["question"])

    radio_key = f"selected_{idx}"
    st.radio("Choose your answer:", shuffled, key=radio_key)

    col1, col2 = st.columns(2)
    with col1:
        st.button("Submit", on_click=submit_answer)
    with col2:
        if st.session_state.answered:
            st.button("Next", on_click=next_question)

    if st.session_state.feedback:
        st.write(st.session_state.feedback)

    st.progress((st.session_state.q_idx + 1) / total_q)
    st.write(f"Current Score: {st.session_state.score} / {total_q}")

else:
    # --- FINAL RESULT ---
    st.subheader("🎉 Quiz Completed!")
    st.success(f"Your final score: {st.session_state.score} / {total_q}")

    percentage = (st.session_state.score / total_q) * 100
    if percentage == 100:
        st.balloons()
        st.write("🌟 Perfect score! You're a genius!")
    elif percentage >= 70:
        st.write("👏 Great job! You really know your stuff.")
    elif percentage >= 40:
        st.write("🙂 Good effort! Keep practicing.")
    else:
        st.write("😅 Don’t worry, try again and you’ll improve!")

    # Restart option
    if st.button("🔁 Restart Quiz"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()

# --- 💧 WATERMARK ---
st.markdown(
    """
    <div style='text-align: center; margin-top: 60px; color: white; font-size: 16px; font-weight: 800;'>
        Created by 🐰 <span style='color:white;'>Buggs Bunny</span>
    </div>
    """,
    unsafe_allow_html=True
)