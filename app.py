from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def cover():
    return render_template('cover.html')  # Cover page

@app.route('/morning')
def morning():
    return render_template('index.html')  # Good Morning page

if __name__ == '__main__':
    app.run(debug=True)
