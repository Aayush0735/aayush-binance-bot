from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "aayush_secret_key"

# In-memory order list (temporary)
orders = []

@app.route('/')
def index():
    return render_template('index.html', orders=orders)

@app.route('/place_order', methods=['POST'])
def place_order():
    item = request.form.get('item')
    quantity = request.form.get('quantity')

    if not item or not quantity:
        flash("Please enter all fields!", "error")
        return redirect(url_for('index'))

    order = {'item': item, 'quantity': quantity}
    orders.append(order)
    flash("Order placed successfully!", "success")
    return render_template('order_success.html', order=order)

if __name__ == '__main__':
    app.run(debug=True)
