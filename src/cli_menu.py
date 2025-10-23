import argparse, logging, sys
from src.basic_bot import BasicBot
from src.advanced.twap import TWAP

def setup_logger(logfile="bot.log"):
    logger = logging.getLogger("binance_cli")
    logger.setLevel(logging.INFO)
    fh = logging.FileHandler(logfile)
    formatter = logging.Formatter("%(asctime)s %(levelname)s %(name)s - %(message)s")
    fh.setFormatter(formatter)
    logger.addHandler(fh)
    sh = logging.StreamHandler(sys.stdout)
    sh.setFormatter(formatter)
    logger.addHandler(sh)
    return logger

def input_symbol():
    return input("Enter symbol (e.g., BTCUSDT): ").strip().upper()

def input_side():
    while True:
        s = input("Side (BUY/SELL): ").strip().upper()
        if s in ("BUY","SELL"):
            return s
        print("Invalid side.")

def input_float(prompt):
    while True:
        try:
            return float(input(prompt).strip())
        except:
            print("Invalid number.")

def menu_loop(bot, logger):
    while True:
        print("\n--- Binance Bot Menu ---")
        print("1) Place MARKET order")
        print("2) Place LIMIT order")
        print("3) Execute TWAP strategy")
        print("4) Get position info")
        print("5) Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            sym = input_symbol(); side = input_side(); qty = input_float("Quantity: ")
            try: print(bot.place_market_order(sym, side, qty))
            except Exception as e: logger.exception("Market failed: %s", e)
        elif choice == "2":
            sym = input_symbol(); side = input_side(); qty = input_float("Quantity: "); price = input_float("Price: ")
            try: print(bot.place_limit_order(sym, side, qty, price))
            except Exception as e: logger.exception("Limit failed: %s", e)
        elif choice == "3":
            sym = input_symbol(); side = input_side(); total = input_float("Total quantity: "); slices = int(input_float("Number of slices: ")); duration = int(input_float("Total duration (seconds): "))
            twap = TWAP(bot, sym, side, total_qty=total, slices=slices, duration=duration, logger=logger); twap.execute()
        elif choice == "4":
            sym = input_symbol()
            try: print(bot.futures_position_information(sym))
            except Exception as e: logger.exception("Position failed: %s", e)
        elif choice == "5":
            print("Bye."); break
        else:
            print("Invalid choice.")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--api-key", required=True)
    parser.add_argument("--api-secret", required=True)
    parser.add_argument("--testnet", action="store_true")
    args = parser.parse_args()
    logger = setup_logger()
    bot = BasicBot(api_key=args.api_key, api_secret=args.api_secret, testnet=args.testnet, logger=logger)
    menu_loop(bot, logger)

if __name__ == '__main__':
    main()
