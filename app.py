import streamlit as st
import time
import random

# ----------------- GAME LOGIC -----------------
def calculate_points(d):
    if d in [1, 5, 9, 11]:
        return 10
    elif d in [4, 7, 8, 10]:
        return 20
    elif d in [2, 3, 6, 12]:
        return 30
    return 0


# ----------------- SESSION STATE -----------------
if "started" not in st.session_state:
    st.session_state.started = False
    st.session_state.players = {}
    st.session_state.attempt = 1
    st.session_state.points = 0
    st.session_state.current_player = ""
    st.session_state.current_second = 1
    st.session_state.game_over = False


# ----------------- UI -----------------
st.title("🕒 Second Hand Game")

if not st.session_state.started:
    st.subheader("Press start to begin the game")
    if st.button("▶ Start Game"):
        st.session_state.started = True
    st.stop()


# ----------------- PLAYER NAME -----------------
if st.session_state.current_player == "":
    st.session_state.current_player = st.text_input(
        "Enter Player Name"
    )

    if st.session_state.current_player == "":
        st.stop()


# ----------------- GAME DISPLAY -----------------
st.subheader(f"Player: {st.session_state.current_player}")
st.write(f"Attempt: {st.session_state.attempt} / 3")
st.write(f"Current Points: {st.session_state.points}")

# Second hand simulation
if st.button("⏹ Stop Second Hand"):
    d = random.randint(1, 12)
    st.session_state.current_second = d
    pts = calculate_points(d)
    st.session_state.points += pts

    st.success(f"Second hand stopped at: {d}")
    st.info(f"Points added: {pts}")

    st.session_state.attempt += 1

    # ----------------- AFTER 3 ATTEMPTS -----------------
    if st.session_state.attempt > 3:
        st.session_state.players[
            st.session_state.current_player
        ] = st.session_state.points

        st.success(
            f"{st.session_state.current_player} scored {st.session_state.points}"
        )

        next_player = st.radio(
            "Is there another player?",
            ["Yes", "No"],
            horizontal=True
        )

        if next_player == "Yes":
            if st.button("Next Player"):
                st.session_state.current_player = ""
                st.session_state.attempt = 1
                st.session_state.points = 0
                st.experimental_rerun()

        else:
            st.session_state.game_over = True


# ----------------- FINAL RESULT -----------------
if st.session_state.game_over:
    st.header("🏆 Final Results")

    st.table(
        [{"Player": k, "Score": v}
         for k, v in st.session_state.players.items()]
    )

    winner = max(
        st.session_state.players,
        key=st.session_state.players.get
    )

    st.success(
        f"🎉 Winner: {winner} "
        f"with {st.session_state.players[winner]} points!"
    )

    st.balloons()

# ----------------- FOOTER -----------------
st.markdown("---")
st.markdown(
    "<center><b>Developed by Navaneeth</b></center>",
    unsafe_allow_html=True
)
