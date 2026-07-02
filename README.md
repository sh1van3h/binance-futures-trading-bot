# Binance Futures Testnet Trading Bot

## Overview

This project is a command-line trading bot built in Python that interacts with the Binance Futures Testnet (USDT-M). It allows users to place both Market and Limit orders while following a clean, modular project structure with input validation, logging, and error handling.

The project was developed as part of a Python Developer application task.

---

## Features

* Place **Market** orders
* Place **Limit** orders
* Supports both **BUY** and **SELL**
* Command Line Interface (CLI) using `argparse`
* Input validation
* Structured project architecture
* Detailed logging of requests, responses, and errors
* Exception handling for invalid input and Binance API errors

---

## Project Structure

```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── logging_config.py
│   ├── orders.py
│   └── validators.py
│
├── logs/
│   └── trading.log
│
├── .env.example
├── .gitignore
├── cli.py
├── config.py
├── requirements.txt
└── README.md
```

---

## Technologies Used

* Python 3
* python-binance
* python-dotenv
* Binance Futures Testnet

---

## Setup

### 1. Clone the repository

```bash
git clone <repository_url>
cd trading_bot
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create a `.env` file

```text
API_KEY=your_api_key
API_SECRET=your_api_secret
```

Generate your API keys from the Binance Futures Testnet.

---

## Running the Application

### Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Limit Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 100000
```

---

## Logging

All API requests, responses, and errors are stored in:

```text
logs/trading.log
```

The repository includes log entries for both a successful Market order and a Limit order.

---

## Error Handling

The application handles:

* Invalid user input
* Missing required parameters
* Binance API errors
* Binance order errors
* Unexpected runtime exceptions

---

## Assumptions

* The user has a Binance Futures Testnet account.
* Valid Testnet API credentials are provided in the `.env` file.
* The account has sufficient test funds before placing orders.

---

## Sample Output

```
============================================================
        BINANCE FUTURES TESTNET TRADING BOT
============================================================

Order Request
------------------------------------------------------------
Symbol      : BTCUSDT
Side        : BUY
Order Type  : MARKET
Quantity    : 0.001

Order Response
------------------------------------------------------------
Order ID       : 18450237408
Status         : FILLED
Executed Qty   : 0.0010
Average Price  : 60442.600000

✅ Order Filled Successfully.
```
