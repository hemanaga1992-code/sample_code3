from flask import Flask, request, render_template_string
import time

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>

<head>

<title>Rabin Karp Pattern Matching</title>

<style>

*{
margin:0;
padding:0;
box-sizing:border-box;
font-family:Arial;
}

body{

height:100vh;

display:flex;

justify-content:center;

align-items:center;

background:
linear-gradient(
135deg,
#11998e,
#38ef7d
);

}

.card{

width:600px;

background:white;

padding:40px;

border-radius:20px;

box-shadow:
0 10px 30px rgba(0,0,0,.2);

text-align:center;

}

h1{
margin-bottom:25px;
}

textarea{

width:100%;

height:120px;

padding:15px;

margin-bottom:15px;

border-radius:10px;

border:2px solid #ddd;

}

input{

width:100%;

padding:15px;

margin-bottom:15px;

border-radius:10px;

border:2px solid #ddd;

}

button{

width:100%;

padding:15px;

background:#007bff;

color:white;

border:none;

border-radius:10px;

font-size:18px;

cursor:pointer;

}

.result{

margin-top:25px;

padding:20px;

background:#eef7ff;

border-radius:15px;

}

</style>

</head>

<body>

<div class="card">

<h1>Rabin–Karp Pattern Search</h1>

<form method="POST">

<textarea
name="text"
placeholder="Enter Text"
required></textarea>

<input
type="text"
name="pattern"
placeholder="Enter Pattern"
required>

<button>
Search Pattern
</button>

</form>

{% if matches is not none %}

<div class="result">

<p>
Positions:
<b>{{ matches }}</b>
</p>

<br>

<p>
Total Matches:
<b>{{ count }}</b>
</p>

<br>

<p>
Execution Time:
<b>{{ exetime }}</b>
seconds
</p>

</div>

{% endif %}

</div>

</body>

</html>
"""


def rabin_karp(text, pattern, d=256, q=101):

    n = len(text)
    m = len(pattern)

    if m > n:
        return []

    h = pow(d, m - 1) % q

    p = 0
    t = 0

    result = []

    for i in range(m):

        p = (
            d * p
            + ord(pattern[i])
        ) % q

        t = (
            d * t
            + ord(text[i])
        ) % q

    for s in range(n - m + 1):

        if p == t:

            if text[s:s + m] == pattern:
                result.append(s)

        if s < n - m:

            t = (
                d *
                (
                    t
                    - ord(text[s]) * h
                )
                + ord(text[s + m])
            ) % q

            if t < 0:
                t += q

    return result


@app.route("/", methods=["GET", "POST"])
def home():

    matches = None
    count = None
    exetime = None

    if request.method == "POST":

        text = request.form["text"]

        pattern = request.form["pattern"]

        start = time.time()

        matches = rabin_karp(
            text,
            pattern
        )

        end = time.time()

        count = len(matches)

        exetime = round(
            end - start,
            6
        )

    return render_template_string(
        HTML,
        matches=matches,
        count=count,
        exetime=exetime
    )


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )