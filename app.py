from flask import Flask, render_template, request
from llm_client import generate_python_code

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    code = ""

    if request.method == "POST":
        prompt = request.form.get("prompt", "").strip()

        if prompt:
            code = generate_python_code(prompt)

    return render_template("index.html", code=code)


if __name__ == "__main__":
    app.run(host="0.0.0.0",port=5000,debug=True, threaded=True)
