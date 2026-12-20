
import streamlit as st
import random

# Page configuration
st.set_page_config(
    page_title="Rock Paper Scissors",
    page_icon="✊",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #101827;
    color: white;
}
h1 {
    text-align: center;
    color: #38bdf8;
}
.subtitle {
    text-align: center;
    color: #cbd5e1;
    font-size: 18px;
}
.result {
    text-align: center;
    font-size: 25px;
    font-weight: bold;
    padding: 15px;
}
</style>
""", unsafe_allow_html=True)

# Game title
st.title("✊ Rock, Paper, Scissors ✌️")
st.markdown(
    '<p class="subtitle">Challenge the computer and test your luck!</p>',
    unsafe_allow_html=True
)

st.divider()

# Initialize scores
if "player_score" not in st.session_state:
    st.session_state.player_score = 0

if "computer_score" not in st.session_state:
    st.session_state.computer_score = 0

if "draws" not in st.session_state:
    st.session_state.draws = 0

if "history" not in st.session_state:
    st.session_state.history = []

# Game options
choices = ["Rock", "Paper", "Scissors"]

# Player selection
st.subheader("🎮 Make Your Choice")

player_choice = st.radio(
    "Choose your move:",
    choices,
    horizontal=True
)

# Play button
if st.button("🚀 Play Round", use_container_width=True):

    computer_choice = random.choice(choices)

    st.session_state.history.append({
        "Player": player_choice,
        "Computer": computer_choice
    })

    # Determine winner
    if player_choice == computer_choice:
        result = "🤝 It's a Draw!"
        st.session_state.draws += 1
        result_color = "#facc15"

    elif (
        (player_choice == "Rock" and computer_choice == "Scissors")
        or (player_choice == "Paper" and computer_choice == "Rock")
        or (player_choice == "Scissors" and computer_choice == "Paper")
    ):
        result = "🎉 You Win!"
        st.session_state.player_score += 1
        result_color = "#4ade80"

    else:
        result = "💻 Computer Wins!"
        st.session_state.computer_score += 1
        result_color = "#fb7185"

    st.session_state.last_player = player_choice
    st.session_state.last_computer = computer_choice
    st.session_state.last_result = result
    st.session_state.last_color = result_color

# Display latest round
if "last_result" in st.session_state:

    st.divider()
    st.subheader("🏆 Round Result")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Your Choice", st.session_state.last_player)

    with col2:
        st.metric("Computer Choice", st.session_state.last_computer)

    st.markdown(
        f'<div class="result" style="color:{st.session_state.last_color}">'
        f'{st.session_state.last_result}</div>',
        unsafe_allow_html=True
    )

# Scoreboard
st.divider()
st.subheader("📊 Scoreboard")

col1, col2, col3 = st.columns(3)

col1.metric("👤 You", st.session_state.player_score)
col2.metric("💻 Computer", st.session_state.computer_score)
col3.metric("🤝 Draws", st.session_state.draws)

# Total rounds
total_rounds = len(st.session_state.history)
st.info(f"Total Rounds Played: {total_rounds}")

# Game history
if st.session_state.history:
    st.subheader("📜 Game History")

    for i, game in enumerate(
        reversed(st.session_state.history), start=1
    ):
        st.write(
            f"Round {total_rounds - i + 1}: "
            f"You: {game['Player']} | "
            f"Computer: {game['Computer']}"
        )

# Reset game
st.divider()

if st.button("🔄 Reset Game", use_container_width=True):

    st.session_state.player_score = 0
    st.session_state.computer_score = 0
    st.session_state.draws = 0
    st.session_state.history = []

    for key in [
        "last_player",
        "last_computer",
        "last_result",
        "last_color"
    ]:
        st.session_state.pop(key, None)

    st.rerun()

st.caption("Made with ❤️ using Python and Streamlit")
