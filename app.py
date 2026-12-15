
from flask import Flask, render_template, request, redirect, url_for, session
import random

app = Flask(__name__)
app.secret_key = "number_guessing_game_secret_key"

QUESTIONS = {
    "easy": [
        {"question": "New Year (January 1) comes in which month number?", "answer": 1, "hint": "It is the very first month of the year."},
        {"question": "How many days are there in a week?", "answer": 7, "hint": "Count from Monday through Sunday."},
        {"question": "How many sides does a triangle have?", "answer": 3, "hint": "It is a three-sided shape."},
        {"question": "How many months are there in one year?", "answer": 12, "hint": "Count January through December."},
        {"question": "How many wheels does a normal bicycle have?", "answer": 2, "hint": "One at the front and one at the back."}
    ],

    "medium": [
        {"question": "How many players are there in one cricket team?", "answer": 11, "hint": "The captain and ten other players make the team."},
        {"question": "How many rings are there in the Olympic symbol?", "answer": 5, "hint": "The symbol has five interlocking rings."},
        {"question": "How many players from one football team are on the field?", "answer": 11, "hint": "The goalkeeper is included."},
        {"question": "How many letters are there in the English alphabet?", "answer": 26, "hint": "It begins with A and ends with Z."},
        {"question": "How many basic states of matter are commonly taught at school?", "answer": 3, "hint": "Think solid, liquid and gas."}
    ],

    "hard": [
        {"question": "How many squares are there on a standard chessboard?", "answer": 64, "hint": "There are 8 rows and 8 columns."},
        {"question": "How many cards are there in a standard deck without jokers?", "answer": 52, "hint": "Four suits, with thirteen cards in each."},
        {"question": "How many keys are there on a standard full-size piano?", "answer": 88, "hint": "It has 52 white keys and 36 black keys."},
        {"question": "How many bones are there in a typical adult human body?", "answer": 206, "hint": "The commonly cited total is a little over 200."},
        {"question": "How many days are there in a leap year?", "answer": 366, "hint": "February gets one extra day."}
    ]
}

LEVELS = {
    "easy": {"label": "Easy", "attempts": 3, "range": "Everyday knowledge"},
    "medium": {"label": "Medium", "attempts": 3, "range": "General knowledge"},
    "hard": {"label": "Hard", "attempts": 2, "range": "Think beyond the obvious"}
}


def start_new_round(level):
    previous = session.get("question_text")

    pool = [
        q for q in QUESTIONS[level]
        if q["question"] != previous
    ]

    question = random.choice(pool or QUESTIONS[level])

    session.update({
        "level": level,
        "question_text": question["question"],
        "answer": question["answer"],
        "hint": question["hint"],
        "attempts_left": LEVELS[level]["attempts"],
        "game_over": False,
        "status": "playing",
        "message": "Enter your answer below. Trust your thinking.",
        "last_guess": None
    })


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        action = request.form.get("action")

        if action == "start":
            level = request.form.get("level", "easy").lower()

            if level not in LEVELS:
                level = "easy"

            start_new_round(level)
            return redirect(url_for("home"))

        if action == "new_round" and session.get("level") in LEVELS:
            start_new_round(session["level"])
            return redirect(url_for("home"))

        if action == "change_level":
            session.clear()
            return redirect(url_for("home"))

        if action == "answer" and "answer" in session and not session.get("game_over"):

            guess = request.form.get("guess", type=int)

            if guess is None:
                session["message"] = "Please enter a valid whole number."

            else:
                session["last_guess"] = guess
                session["attempts_left"] -= 1

                if guess == session["answer"]:
                    session["message"] = (
                        f"Brilliant! {session['answer']} is the correct answer."
                    )
                    session["status"] = "won"
                    session["game_over"] = True

                elif session["attempts_left"] <= 0:
                    session["message"] = (
                        f"Round complete. The correct answer was {session['answer']}."
                    )
                    session["status"] = "lost"
                    session["game_over"] = True

                else:
                    direction = (
                        "Too low"
                        if guess < session["answer"]
                        else "Too high"
                    )

                    session["message"] = (
                        f"{direction}. Give it another thought."
                    )

            return redirect(url_for("home"))

    level = session.get("level")
    question = None

    if level in LEVELS and "question_text" in session:
        question = {
            "text": session["question_text"],
            "hint": session["hint"]
        }

    return render_template(
        "index.html",
        levels=LEVELS,
        level=level,
        level_label=LEVELS[level]["label"] if level in LEVELS else None,
        level_range=LEVELS[level]["range"] if level in LEVELS else None,
        question=question,
        attempts_left=session.get("attempts_left", 0),
        total_attempts=LEVELS[level]["attempts"] if level in LEVELS else 0,
        game_over=session.get("game_over", False),
        status=session.get("status", ""),
        message=session.get("message", ""),
        last_guess=session.get("last_guess")
    )


if __name__ == "__main__":
    app.run(debug=True)
