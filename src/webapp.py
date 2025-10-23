from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import logging, os
from src.basic_bot import BasicBot

app = Flask(__name__, template_folder='templates')
app.secret_key = os.environ.get('FLASK_SECRET','dev_secret')
logger = logging.getLogger('flask_binance')
logger.setLevel(logging.INFO)
fh = logging.FileHandler('bot.log')
fh.setFormatter(logging.Formatter('%(asctime)s %(levelname)s %(name)s - %(message)s'))
logger.addHandler(fh)

def get_bot(api_key, api_secret, testnet=True):
    return BasicBot(api_key=api_key, api_secret=api_secret, testnet=testnet, logger=logger)

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/order', methods=['POST'])
def order():
    api_key = request.form.get('api_key') or os.environ.get('BINANCE_API_KEY')
    api_secret = request.form.get('api_secret') or os.environ.get('BINANCE_API_SECRET')
    if not api_key or not api_secret:
        flash('API credentials required (or set env vars)', 'danger')
        return redirect(url_for('index'))
    bot = get_bot(api_key, api_secret, testnet=(request.form.get('testnet')=='on'))
    symbol = request.form.get('symbol','').upper()
    side = request.form.get('side','').upper()
    otype = request.form.get('order_type')
    quantity = request.form.get('quantity')
    price = request.form.get('price')
    try:
        quantity = float(quantity)
    except:
        flash('Invalid quantity', 'danger'); return redirect(url_for('index'))
    try:
        if otype == 'MARKET':
            resp = bot.place_market_order(symbol, side, quantity)
        else:
            resp = bot.place_limit_order(symbol, side, quantity, float(price))
        flash('Order placed. See response below.', 'success')
        return render_template('index.html', last_response=resp)
    except AssertionError as ae:
        flash(str(ae), 'danger'); return redirect(url_for('index'))
    except Exception as e:
        logger.exception('Order failed: %s', e); flash('Order failed: '+str(e), 'danger'); return redirect(url_for('index'))

@app.route('/api/order', methods=['POST'])
def api_order():
    data = request.json or {}
    api_key = data.get('api_key') or os.environ.get('BINANCE_API_KEY')
    api_secret = data.get('api_secret') or os.environ.get('BINANCE_API_SECRET')
    if not api_key or not api_secret:
        return jsonify({'error':'api credentials required'}), 400
    bot = get_bot(api_key, api_secret, testnet=(data.get('testnet',True)))
    symbol = data.get('symbol','').upper(); side = data.get('side','').upper(); otype = data.get('order_type','MARKET'); quantity = data.get('quantity'); price = data.get('price')
    try:
        quantity = float(quantity)
    except:
        return jsonify({'error':'invalid quantity'}), 400
    try:
        if otype == 'MARKET':
            resp = bot.place_market_order(symbol, side, quantity)
        else:
            resp = bot.place_limit_order(symbol, side, quantity, float(price))
        return jsonify({'ok':True,'response':resp})
    except Exception as e:
        logger.exception('API order failed: %s', e)
        return jsonify({'error':str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
