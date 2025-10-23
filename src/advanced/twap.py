import time
import logging
from src.basic_bot import BasicBot

class TWAP:
    def __init__(self, bot: BasicBot, symbol: str, side: str, total_qty: float, slices: int, duration: int, logger=None):
        self.bot = bot
        self.symbol = symbol
        self.side = side
        self.total_qty = total_qty
        self.slices = max(1, slices)
        self.duration = max(1, duration)
        self.logger = logger or logging.getLogger("TWAP")

    def execute(self):
        qty_per_slice = self.total_qty / self.slices
        interval = self.duration / self.slices
        self.logger.info("Executing TWAP: slices=%d, qty_per_slice=%s, interval=%s", self.slices, qty_per_slice, interval)
        results = []
        for i in range(self.slices):
            try:
                r = self.bot.place_market_order(self.symbol, self.side, qty_per_slice)
                results.append(r)
                self.logger.info("Slice %d executed", i+1)
            except Exception as e:
                self.logger.exception("Error executing slice %d: %s", i+1, e)
            if i < self.slices - 1:
                time.sleep(interval)
        return results
