from binance.client import Client
import logging

class BasicBot:
    """
    Basic wrapper around Binance Futures (USDT-M) for testnet use.
    Use api_key and api_secret to instantiate. Set testnet=True to use the testnet base URL.
    """
    def __init__(self, api_key: str, api_secret: str, testnet: bool = True, logger=None):
        self.api_key = api_key
        self.api_secret = api_secret
        self.testnet = testnet
        self.client = None
        self.logger = logger or logging.getLogger("BasicBot")
        self._init_client()

    def _init_client(self):
        if self.client:
            return
        self.client = Client(self.api_key, self.api_secret)
        # python-binance may use different attributes; set futures base if testnet requested
        if self.testnet:
            # For futures testnet base URL
            try:
                # Some versions expose FUTURES_URL; set base endpoint for futures
                self.client.FUTURES_URL = "https://testnet.binancefuture.com"
            except Exception:
                pass
            self.logger.info("Initialized client in TESTNET mode")
        else:
            self.logger.info("Initialized client in LIVE mode")

    def place_market_order(self, symbol: str, side: str, quantity: float, reduce_only: bool=False):
        symbol = symbol.upper()
        side = side.upper()
        if side not in ("BUY", "SELL"):
            raise AssertionError("side must be BUY or SELL")
        params = dict(symbol=symbol, side=side, type="MARKET", quantity=quantity)
        try:
            resp = self.client.futures_create_order(**params)
            self.logger.info("Market order placed: %s", resp)
            return resp
        except Exception as e:
            self.logger.exception("Error placing market order: %s", e)
            raise

    def place_limit_order(self, symbol: str, side: str, quantity: float, price: float, time_in_force='GTC'):
        symbol = symbol.upper()
        side = side.upper()
        if side not in ("BUY", "SELL"):
            raise AssertionError("side must be BUY or SELL")
        params = dict(symbol=symbol, side=side, type="LIMIT", timeInForce=time_in_force, quantity=quantity, price=str(price))
        try:
            resp = self.client.futures_create_order(**params)
            self.logger.info("Limit order placed: %s", resp)
            return resp
        except Exception as e:
            self.logger.exception("Error placing limit order: %s", e)
            raise

    def futures_account(self):
        try:
            return self.client.futures_account()
        except Exception as e:
            self.logger.exception("Error fetching account info: %s", e)
            raise

    def futures_position_information(self, symbol: str = None):
        try:
            return self.client.futures_position_information(symbol=symbol) if symbol else self.client.futures_position_information()
        except Exception as e:
            self.logger.exception("Error fetching position info: %s", e)
            raise
