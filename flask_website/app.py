from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        print(f"Received message from {name} ({email}): {message}")
        return redirect(url_for('thank_you', name=name))
    return render_template('contact.html')

@app.route('/thankyou')
def thank_you():
    name = request.args.get('name')
    return f"<h2>Thank you, {name}! Your message has been received.</h2>"

if __name__ == '__main__':
    app.run(debug=True)
