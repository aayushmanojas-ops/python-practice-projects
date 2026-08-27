from flask import Flask, request, render_template_string
import re

app = Flask(__name__)

EMOTIONS = {
    "angry": ["angry", "mad", "furious", "annoyed", "irritated"],
    "sad": ["sad", "hurt", "upset", "lonely", "disappointed"],
    "anxious": ["anxious", "worried", "nervous", "scared", "overwhelmed"],
    "embarrassed": ["embarrassed", "ashamed", "awkward"],
    "frustrated": ["frustrated", "stuck", "fed up"]
}

COACHING = {
    "angry": "It sounds like anger may be present. Pause and separate what happened from what you think it means.",
    "sad": "It sounds like this hurt or disappointed you. Try naming what you expected and what actually happened.",
    "anxious": "It sounds like worry may be involved. Separate facts from predictions: what do you know for sure?",
    "embarrassed": "Embarrassment can make an event feel bigger. Give yourself a moment before judging yourself.",
    "frustrated": "Frustration can signal that something important isn't going as expected. Identify what you can control next.",
    "unclear": "I can't confidently identify the emotion. Try: 'I feel ___ because ___.'"
}

def detect_emotion(text):
    text = text.lower()
    for emotion, words in EMOTIONS.items():
        for word in words:
            if re.search(r"\b" + re.escape(word) + r"\b", text):
                return emotion
    return "unclear"

PAGE = """
<!doctype html>
<html>
<head>
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>EQ Coach</title>
<style>
body{font-family:system-ui;margin:0;background:#f3f5f9;color:#172033}
header{background:#172033;color:white;padding:28px 18px}
main{max-width:700px;margin:auto;padding:16px}
.card{background:white;padding:20px;margin:14px 0;border-radius:16px}
textarea,input{width:100%;box-sizing:border-box;padding:13px;margin:7px 0;border:1px solid #ccd2df;border-radius:10px;font:inherit}
textarea{min-height:120px}
button{padding:12px 16px;border:0;border-radius:10px;margin:5px 0;font-weight:bold}
.result{white-space:pre-wrap;background:#eef1f6;padding:15px;border-radius:10px;margin-top:12px}
.scenario{display:block;width:100%;text-align:left;background:#eef1f6}
small{color:#596579}
</style>
</head>
<body>
<header>
<h1>🧠 EQ Coach</h1>
<p>Practice emotional awareness and constructive responses.</p>
</header>
<main>

<div class="card">
<h2>How are you feeling?</h2>
<small>This is an educational prototype, not therapy or diagnosis.</small>
<form method="post">
<textarea name="message" placeholder="Example: I felt frustrated because my friend didn't reply..."></textarea>
<button name="action" value="coach">Reflect with me</button>
</form>
{% if result %}
<div class="result">{{result}}</div>
{% endif %}
</div>

<div class="card">
<h2>Practice scenarios</h2>
<button class="scenario" onclick="fill('A friend has not replied to my message. I feel...')">A friend hasn't replied</button>
<button class="scenario" onclick="fill('Someone criticized my work in front of others. I feel...')">Unexpected criticism</button>
<button class="scenario" onclick="fill('I worked hard but did not get the result I wanted. I feel...')">A disappointing result</button>
</div>

<div class="card">
<h2>Fact vs interpretation</h2>
<form method="post">
<input name="situation" placeholder="What objectively happened?">
<input name="thought" placeholder="What did your mind tell you it meant?">
<button name="action" value="reframe">Separate them</button>
</form>
{% if reframe %}
<div class="result">{{reframe}}</div>
{% endif %}
</div>

<div class="card">
<small><b>Safety:</b> This prototype is not a therapist, doctor, or emergency service. For urgent situations, contact a trusted adult, local emergency services, or a qualified professional.</small>
</div>

</main>
<script>
function fill(text){
  document.querySelector("textarea").value=text;
  document.querySelector("textarea").focus();
}
</script>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    reframe = ""

    if request.method == "POST":
        action = request.form.get("action")

        if action == "coach":
            message = request.form.get("message", "").strip()
            if message:
                emotion = detect_emotion(message)
                result = "Possible emotion: " + emotion + "\n\n" + COACHING[emotion]
            else:
                result = "Please write something first."

        elif action == "reframe":
            situation = request.form.get("situation", "").strip()
            thought = request.form.get("thought", "").strip()

            if situation and thought:
                reframe = (
                    "FACT:\n" + situation +
                    "\n\nINTERPRETATION:\n" + thought +
                    "\n\nTRY:\nWhat is one other explanation that could also fit the facts?"
                    "\n\nNEXT STEP:\nWhat is one calm, constructive action you can take?"
                )
            else:
                reframe = "Please fill in both fields."

    return render_template_string(PAGE, result=result, reframe=reframe)

if __name__ == "__main__":
    app.run(debug=True)
