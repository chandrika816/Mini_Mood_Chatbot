# app.py

from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    response = ""
    emoji = "🤖"

    if request.method == "POST":

        mood = request.form["mood"].lower()

        if mood == "happy":
            response = "Happiness grows when you share it with others. Keep shining and spread positivity everywhere!"
            emoji = "😊"

        elif mood == "sad":
            response = "Every storm runs out of rain. Better days are waiting for you."
            emoji = "💙"

        elif mood == "angry":
            response = "A calm mind is more powerful than an angry reaction."
            emoji = "😌"

        elif mood == "tired":
            response = "Rest today and recharge yourself for tomorrow."
            emoji = "😴"

        elif mood == "excited":
            response = "Your excitement is your superpower. Use it to do amazing things!"
            emoji = "🔥"

        elif mood == "stressed":
            response = "Slow down and breathe. Peace begins with a calm mind."
            emoji = "🌿"

        elif mood == "bored":
            response = "Try something new today and make your day exciting."
            emoji = "🎵"

        elif mood == "lonely":
            response = "You are stronger and more valuable than you think."
            emoji = "🤗"

        elif mood == "confused":
            response = "Confusion is the first step toward understanding."
            emoji = "🤔"

        elif mood == "motivated":
            response = "Keep moving forward. Great things are waiting for you."
            emoji = "💪"

        else:
            response = "Please enter a valid emotion."
            emoji = "⚠️"

    return render_template(
        "index.html",
        response=response,
        emoji=emoji
    )


if __name__ == "__main__":
    app.run(debug=True)