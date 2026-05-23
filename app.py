
from flask import Flask, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():

    result = ""

    if request.method == 'POST':

        amount = float(request.form['amount'])

        from_currency = request.form['from_currency']

        to_currency = request.form['to_currency']

        rates = {
            'USD': 83,
            'INR': 1,
            'EUR': 90,
            'GBP': 105
        }

        inr_amount = amount * rates[from_currency]

        result = round(inr_amount / rates[to_currency], 2)

    return f'''

    <html>

    <head>

    
    <link rel="stylesheet" href="/static/style.css">


    </head>

    <body>

    <div class="container">

    <h1>Currency Converter</h1>

    <form method="POST">

    <input type="number"
    step="0.01"
    name="amount"
    placeholder="Enter Amount"
    required>

    <select name="from_currency">

    <option value="USD">USD</option>
    <option value="INR">INR</option>
    <option value="EUR">EUR</option>
    <option value="GBP">GBP</option>

    </select>

    <select name="to_currency">

    <option value="INR">INR</option>
    <option value="USD">USD</option>
    <option value="EUR">EUR</option>
    <option value="GBP">GBP</option>

    </select>

    <button type="submit">
    Convert
    </button>

    </form>

    <h2>
    Converted Amount : {result}
    </h2>

    </div>

    </body>

    </html>

    '''

if __name__ == '__main__':
    app.run(debug=True)
