import os
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/home_loan')
def home_loan():
    return render_template('home_loan.html')


@app.route('/mutual')
def mutual():
    return render_template('mutual.html')


@app.route('/real')
def real():
    return render_template('real.html')


@app.route('/update')
def update():
    return render_template('update.html')


@app.route('/achivement')
def achivement():
    return render_template('achivement.html')


@app.route('/application_details')
def application_details():
    return render_template('application_details.html')


@app.route('/contact-link')
def contact_link():
    return render_template('contact_link.html')


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5001))
    app.run(host='0.0.0.0', port=port)
