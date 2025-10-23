"""CLI: Place a market order"""
from src.basic_bot import BasicBot
import argparse, logging, sys

def setup_logger():
    logger = logging.getLogger("market_cli")
    logger.setLevel(logging.INFO)
    fh = logging.FileHandler("bot.log")
    formatter = logging.Formatter("%(asctime)s %(levelname)s %(name)s - %(message)s")
    fh.setFormatter(formatter)
    logger.addHandler(fh)
    sh = logging.StreamHandler(sys.stdout)
    sh.setFormatter(formatter)
    logger.addHandler(sh)
    return logger

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("symbol")
    parser.add_argument("side", choices=["BUY","SELL"])
    parser.add_argument("quantity", type=float)
    parser.add_argument("--api-key", required=True)
    parser.add_argument("--api-secret", required=True)
    parser.add_argument("--testnet", action="store_true")
    args = parser.parse_args()

    logger = setup_logger()
    bot = BasicBot(api_key=args.api_key, api_secret=args.api_secret, testnet=args.testnet, logger=logger)
    resp = bot.place_market_order(args.symbol, args.side, args.quantity)
    print(resp)

if __name__ == '__main__':
    main()
