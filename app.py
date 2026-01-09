from flask import Flask, render_template

# Create a app variable (any name can be valid)

app = Flask(__name__)


# Define Routes 

@app.route('/')

def home():
    # return "<h1>Hayyyy Nagarjun </h1>"
    return render_template('index.html', name="Vijay")


@app.route('/about')

def about():
    # return "This is About page"
    return render_template("about.html")


# to run app

if __name__ == "__main__":
    app.run(debug=True)
