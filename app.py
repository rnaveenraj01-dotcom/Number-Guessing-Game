
from flask import Flask, render_template, request, session
import random

app = Flask(__name__)
app.secret_key = "number_game_secret_key"


def generate_number(previous=None):
    numbers = list(range(1, 101))

    if previous is not None:
        numbers.remove(previous)

    return random.choice(numbers)


def new_game():
    previous = session.get("number")

    session["number"] = generate_number(previous)
    session["chances"] = 3
    session["game_over"] = False
    session["message"] = "Guess the secret number!"
    session["status"] = "playing"


@app.route("/", methods=["GET", "POST"])
def home():

    if "number" not in session:
        new_game()

    if request.method == "POST":

        action = request.form.get("action")

        if action == "restart":
            new_game()

        elif not session["game_over"]:

            try:
                guess = int(request.form.get("guess", ""))

                if guess < 1 or guess > 100:
                    session["message"] = "Enter a number between 1 and 100!"

                else:
                    answer = session["number"]
                    session["chances"] -= 1

                    if guess == answer:

                        session["message"] = (
                            f"🎉 Your answer is correct! "
                            f"You win. Congratulations! "
                            f"Correct Answer: {answer}"
                        )

                        session["game_over"] = True
                        session["status"] = "won"

                    elif session["chances"] == 0:

                        session["message"] = (
                            f"😢 You Lose! "
                            f"The correct answer is {answer}."
                        )

                        session["game_over"] = True
                        session["status"] = "lost"

                    elif guess < answer:

                        session["message"] = "Too Low! Try a higher number."

                    else:

                        session["message"] = "Too High! Try a lower number."

            except (ValueError, TypeError):
                session["message"] = "Please enter a valid number!"

    return render_template(
        "index.html",
        chances=session["chances"],
        message=session["message"],
        game_over=session["game_over"],
        status=session["status"]
    )


if __name__ == "__main__":
    app.run(debug=True)
