from flask import Flask, render_template, request, redirect, url_for
import ShoppingCart

app = Flask(__name__)

@app.route('/')
def home():
    items = ShoppingCart.get_cart()
    total = ShoppingCart.get_total()
    return render_template('index.html', items=items, total=total)

@app.route('/add', methods=['POST'])
def add():
    item = request.form['item']
    price = float(request.form['price'])
    qty = int(request.form['quantity'])
    ShoppingCart.add_item(item, price, qty)
    return redirect(url_for('cart'))

@app.route('/cart')
def cart():
    items = ShoppingCart.get_cart()
    total = ShoppingCart.get_total()
    return render_template('cart.html', items=items, total=total)

if __name__ == "__main__":
    app.run(debug=True)
