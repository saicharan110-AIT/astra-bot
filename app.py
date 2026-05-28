from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def get_response(msg):
    msg = msg.lower()

    if "hi" in msg or "hello" in msg:
        return "Hi 👋 nenu Astra bot. Ela help cheyali?"

    elif "nee peru" in msg:
        return "Naa peru Astra 🤖"

    elif "ela unnav" in msg:
        return "Nenu bagunna 😊 nuvvu ela unnav?"

    elif "bye" in msg:
        return "Bye 👋 malli kaluddam!"

    else:
        return "Ardham kaledu 😅 inkonchem clear ga cheppu"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chat():
    data = request.get_json()
    user_msg = data["msg"]
    reply = get_response(user_msg)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)