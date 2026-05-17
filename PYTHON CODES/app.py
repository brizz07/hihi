from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html", show_hearts=False)

@app.route("/love")
def love():
    return render_template("index.html", show_hearts=True)

if __name__ == "__main__":
    app.run(debug=True)