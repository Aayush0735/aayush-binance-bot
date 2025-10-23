# Binance Futures Simplified Trading Bot (USDT-M) - Final ZIP

## Overview
This project implements a simplified CLI + Web UI trading bot for Binance USDT-M Futures (Testnet).
It includes market and limit order support, a TWAP strategy, and a simulated OCO example.

## Structure
```
/ (project root)
├── bot.log
├── README.md
├── report.pdf
└── src/
    ├── __init__.py
    ├── basic_bot.py
    ├── market_orders.py
    ├── limit_orders.py
    ├── cli_menu.py
    ├── webapp.py
    └── advanced/
        ├── __init__.py
        ├── twap.py
        └── oco.py
templates/
  index.html
```

## Quick start
1. Create a virtualenv and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate   # or venv\Scripts\Activate.ps1 on Windows PowerShell
   pip install -U pip
   pip install python-binance flask
   ```
2. Run the CLI (from project root):
   ```bash
   python -m src.cli_menu --api-key YOUR --api-secret YOUR --testnet
   ```
3. Run the Flask web UI:
   ```bash
   python -m src.webapp
   # open http://127.0.0.1:5000
   ```

## Notes
- Do not commit real API keys.
- The OCO implementation for futures is simulated.
