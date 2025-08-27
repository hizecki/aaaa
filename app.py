from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route("/p1")
def p1():
    return render_template("historia.html")

@app.route('/p2')
def p2():
    return render_template('avioes.html')

@app.route("/p3")
def p3():
    return render_template("contato.html")

if __name__ == '__main__':
    app.run(debug=True)

