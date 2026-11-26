from collections import Counter

from flask import Flask, render_template, request
from jinja2 import DictLoader

LAYOUT = """<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <title>{% block title %}Flask Project{% endblock %}</title>
</head>
<body>
  <header>
    <h1>Flask Project</h1>
    <nav>
      <a href="{{ url_for('home') }}">Home</a>
      <a href="{{ url_for('about') }}">About</a>
      <a href="{{ url_for('post') }}">Text Analyzer</a>
    </nav>
  </header>
  <main>
    {% block content %}{% endblock %}
  </main>
</body>
</html>"""

HOME = """{% extends 'layout.html' %}
{% block content %}
<h2>Welcome</h2>
<p>A small Flask demo: home, about, and a text analyzer.</p>
<a href="{{ url_for('post') }}">Open the Text Analyzer</a>
{% endblock %}"""

ABOUT = """{% extends 'layout.html' %}
{% block content %}
<h2>About</h2>
<p>Day 26 of 30 Days of Python: three routes, one shared layout, Jinja templating.</p>
{% endblock %}"""

POST = """{% extends 'layout.html' %}
{% block content %}
<h2>Text Analyzer</h2>
<form method="POST" action="{{ url_for('post') }}">
  <textarea name="content" rows="8">{{ content or '' }}</textarea>
  <button type="submit">Analyze</button>
</form>
{% if content is defined and content %}
<section class="results">
  <h3>Results</h3>
  <ul>
    <li>Word count: <strong>{{ words }}</strong></li>
    <li>Character count: <strong>{{ chars }}</strong></li>
    <li>Most frequent word ({{ freq }}x): <strong>{{ most_frequent | join(', ') }}</strong></li>
  </ul>
</section>
{% endif %}
{% endblock %}"""

TEMPLATES = {
    "layout.html": LAYOUT,
    "home.html": HOME,
    "about.html": ABOUT,
    "post.html": POST,
}

app = Flask(__name__)
app.jinja_loader = DictLoader(TEMPLATES)
# disables browser caching of static files so css edits show on plain refresh
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 0


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/post", methods=["GET", "POST"])
def post():
    if request.method == "POST":
        content = request.form["content"]
        words = [w.strip(".,!?;:()\"'’‘-") for w in content.lower().split()]
        words = [w for w in words if w]
        counts = Counter(words)
        top_freq = counts.most_common(1)[0][1] if counts else 0
        most_frequent = [w for w, c in counts.items() if c == top_freq]
        return render_template(
            "post.html",
            content=content,
            words=len(words),
            chars=len(content),
            most_frequent=most_frequent,
            freq=top_freq,
        )
    return render_template("post.html")


def run_demo():
    client = app.test_client()

    for label, response in [
        ("GET /", client.get("/")),
        ("GET /about", client.get("/about")),
        ("GET /post (empty form)", client.get("/post")),
    ]:
        body = response.data.decode()
        print(f"{label} -> {response.status_code}")
        if label == "GET /":
            print("  nav:", " ".join(body.split("<nav>")[1].split("</nav>")[0].split()))
        if label.startswith("GET /post"):
            print("  textarea present:", "<textarea" in body, "| Results present:", "Results" in body)

    print("\nPOST /post with sample text")
    sample = "the quick brown fox jumps over the lazy dog. The dog barks; the FOX runs!"
    body = client.post("/post", data={"content": sample}).data.decode()
    for line in body.splitlines():
        if "Word count" in line or "Character count" in line or "Most frequent" in line:
            print(" ", line.strip())


if __name__ == "__main__":
    run_demo()
