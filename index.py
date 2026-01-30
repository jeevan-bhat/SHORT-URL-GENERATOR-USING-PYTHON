# from flask import Flask
import random
import string
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def createdb():
    conn = sqlite3.connect('urls.db')
    cur = conn.cursor()
    cur.execute('''
      CREATE TABLE IF NOT EXISTS urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            long_url TEXT NOT NULL,
            short_code TEXT UNIQUE NOT NULL
            )
    ''')
    conn.commit()
    conn.close()

createdb()


def generate_random(length=6):
    characters=string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))

# generate_random()



@app.route("/", methods= ["GET","POST"])
def index():
    # return "<p>Hello, World!</p>"
    short_url=None

    if request.method=="POST":
        long_url = request.form["long_url"]
        short_code=generate_random()

        Conn=sqlite3.connect("urls.db")
        cur=Conn.cursor()
        cur.execute(
            "INSERT INTO urls(long_url,short_code) VALUES(?,?)",
            (long_url, short_code)
        )
        Conn.commit()
        Conn.close()

        short_url = request.host_url + short_code

    return render_template("index.html", short_url=short_url)



@app.route("/<short_code>")
def redirect_url(short_code):
    conn = sqlite3.connect("urls.db")
    cur = conn.cursor()
    cur.execute(
        "SELECT long_url FROM urls WHERE short_code = ?",
        (short_code,)
    )
    result=cur.fetchone()
    conn.close()

    if result:
       return redirect(result[0])

    else:
        return "eerror while finding page::",404




if __name__ == "__main__":
        app.run(debug=True)




