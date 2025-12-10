from flask import Flask, render_template, Response, request, jsonify
import cv2
import random
from gesture_recognition import detect_gesture

app = Flask(__name__)

# ---------------------------------------------------
# GLOBAL VARIABLES
# ---------------------------------------------------
current_detected_gesture = "Detecting..."
history_list = []
score = {"user": 0, "ai": 0, "draw": 0}

# ---------------------------------------------------
# VIDEO CAPTURE
# ---------------------------------------------------
camera = cv2.VideoCapture(0)


def generate_frames():
    global current_detected_gesture

    while True:
        success, frame = camera.read()
        if not success:
            break

        frame = cv2.flip(frame, 1)

        # Detect gesture
        gesture = detect_gesture(frame)
        if gesture:
            current_detected_gesture = gesture.capitalize()

        ret, buffer = cv2.imencode(".jpg", frame)
        frame = buffer.tobytes()

        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n" + frame + b"\r\n"
        )

# ---------------------------------------------------
# WINNER LOGIC FIXED
# ---------------------------------------------------

def get_winner(user, ai):
    user = user.lower()
    ai = ai.lower()

    if user == ai:
        return "Draw"

    if (
        (user == "rock" and ai == "scissors") or
        (user == "paper" and ai == "rock") or
        (user == "scissors" and ai == "paper")
    ):
        return "You Win!"

    return "AI Wins!"

# ---------------------------------------------------
# ROUTES
# ---------------------------------------------------

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/play")
def play():
    return render_template("play.html")

@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/history")
def history():
    return render_template("history.html", history=history_list, score=score)


@app.route("/video_feed")
def video_feed():
    return Response(generate_frames(), mimetype="multipart/x-mixed-replace; boundary=frame")


@app.route("/current_gesture")
def current_gesture():
    return jsonify({"gesture": current_detected_gesture})


@app.route("/play_round")
def play_round():
    global score, history_list

    user_move = request.args.get("gesture", "Unknown").capitalize()

    # AI move
    ai_move = random.choice(["Rock", "Paper", "Scissors"])

    # Determine result using fixed logic
    result = get_winner(user_move, ai_move)

    # Update score
    if result == "Draw":
        score["draw"] += 1
    elif result == "You Win!":
        score["user"] += 1
    else:
        score["ai"] += 1

    # Store in history
    history_list.append({
        "user": user_move,
        "ai": ai_move,
        "result": result
    })

    return jsonify({
        "user": user_move,
        "ai_choice": ai_move,
        "result": result
    })

# ---------------------------------------------------
# START APP
# ---------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True, port=5065)
