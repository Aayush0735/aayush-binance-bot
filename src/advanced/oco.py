import logging, time
from src.basic_bot import BasicBot

class SimulatedOCO:
    def __init__(self, bot: BasicBot, symbol: str, side: str, qty: float, tp_price: float, sl_price: float, logger=None, poll_interval=2):
        self.bot = bot
        self.symbol = symbol
        self.side = side
        self.qty = qty
        self.tp_price = tp_price
        self.sl_price = sl_price
        self.logger = logger or logging.getLogger("SimulatedOCO")
        self.poll_interval = poll_interval
        self._active = True

    def place_child_orders(self):
        opp_side = "SELL" if self.side == "BUY" else "BUY"
        try:
            tp = self.bot.place_limit_order(self.symbol, opp_side, self.qty, self.tp_price)
            sl = self.bot.client.futures_create_order(symbol=self.symbol, side=opp_side, type="STOP_MARKET", stopPrice=str(self.sl_price), closePosition=False, quantity=self.qty)
            self.logger.info("Placed TP and SL") 
            return tp, sl
        except Exception as e:
            self.logger.exception("Error placing OCO children: %s", e)
            raise

    def monitor(self):
        self.logger.info("Starting OCO monitor loop (naive)")
        while self._active:
            time.sleep(self.poll_interval)

    def execute(self):
        tp, sl = self.place_child_orders()
        return {"tp": tp, "sl": sl}
