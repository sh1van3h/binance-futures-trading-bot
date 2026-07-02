import argparse

from binance.enums import ORDER_TYPE_LIMIT
from binance.exceptions import BinanceAPIException, BinanceOrderException

from bot.orders import place_order
from bot.validators import (
    validate_order_type,
    validate_price,
    validate_quantity,
    validate_side,
)


def parse_arguments():
    parser = argparse.ArgumentParser(
        prog="Trading Bot",
        description="Binance Futures Testnet Trading Bot",
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading symbol (Example: BTCUSDT)",
    )

    parser.add_argument(
        "--side",
        required=True,
        help="BUY or SELL",
    )

    parser.add_argument(
        "--type",
        required=True,
        help="MARKET or LIMIT",
    )

    parser.add_argument(
        "--quantity",
        required=True,
        type=float,
        help="Order quantity",
    )

    parser.add_argument(
        "--price",
        type=float,
        help="Price for LIMIT order",
    )

    return parser.parse_args()


def print_banner():
    print("\n" + "=" * 60)
    print("        BINANCE FUTURES TESTNET TRADING BOT")
    print("=" * 60)


def print_order_summary(args):
    print("\nOrder Request")
    print("-" * 60)

    print(f"Symbol      : {args.symbol.upper()}")
    print(f"Side        : {args.side.upper()}")
    print(f"Order Type  : {args.type.upper()}")
    print(f"Quantity    : {args.quantity}")

    if args.type.upper() == "LIMIT":
        print(f"Price       : {args.price}")


def print_response(order):
    print("\nOrder Response")
    print("-" * 60)

    print(f"Order ID       : {order['order_id']}")
    print(f"Symbol         : {order['symbol']}")
    print(f"Side           : {order['side']}")
    print(f"Order Type     : {order['order_type']}")
    print(f"Status         : {order['status']}")
    print(f"Original Qty   : {order['original_qty']}")
    print(f"Executed Qty   : {order['executed_qty']}")
    print(f"Average Price  : {order['average_price']}")

    print("-" * 60)

    if order["status"] == "FILLED":
        print("✅ Order Filled Successfully.")
    elif order["status"] == "NEW":
        print("ℹ️ Order Accepted and Waiting to Execute.")
    else:
        print(f"ℹ️ Current Status : {order['status']}")


def main():
    try:
        args = parse_arguments()

        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)

        price = None

        if order_type == ORDER_TYPE_LIMIT:
            price = validate_price(args.price)

        print_banner()

        print_order_summary(args)

        order = place_order(
            symbol=args.symbol.upper(),
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
        )

        print_response(order)

    except ValueError as e:
        print(f"\n❌ Validation Error: {e}")

    except BinanceOrderException as e:
        print(f"\n❌ Binance Order Error: {e}")

    except BinanceAPIException as e:
        print(f"\n❌ Binance API Error: {e}")

    except Exception as e:
        print(f"\n❌ Unexpected Error: {e}")


if __name__ == "__main__":
    main()