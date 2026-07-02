from time import sleep

from binance.enums import (
    ORDER_TYPE_LIMIT,
    ORDER_TYPE_MARKET,
    TIME_IN_FORCE_GTC,
)
from binance.exceptions import BinanceAPIException, BinanceOrderException

from bot.client import client
from bot.logging_config import logger


def get_order(symbol: str, order_id: int):
    return client.futures_get_order(
        symbol=symbol,
        orderId=order_id,
    )


def format_order_response(response):
    return {
        "order_id": response.get("orderId"),
        "symbol": response.get("symbol"),
        "side": response.get("side"),
        "order_type": response.get("type"),
        "status": response.get("status"),
        "original_qty": response.get("origQty"),
        "executed_qty": response.get("executedQty"),
        "average_price": response.get("avgPrice"),
    }


def place_market_order(
    symbol: str,
    side: str,
    quantity: float,
):
    logger.info(
        f"MARKET Order Request | Symbol={symbol}, Side={side}, Quantity={quantity}"
    )

    response = client.futures_create_order(
        symbol=symbol,
        side=side,
        type=ORDER_TYPE_MARKET,
        quantity=quantity,
    )

    logger.info(f"MARKET Order Response | {response}")

    return response


def place_limit_order(
    symbol: str,
    side: str,
    quantity: float,
    price: float,
):
    logger.info(
        f"LIMIT Order Request | Symbol={symbol}, Side={side}, Quantity={quantity}, Price={price}"
    )

    response = client.futures_create_order(
        symbol=symbol,
        side=side,
        type=ORDER_TYPE_LIMIT,
        quantity=quantity,
        price=price,
        timeInForce=TIME_IN_FORCE_GTC,
    )

    logger.info(f"LIMIT Order Response | {response}")

    return response


def place_order(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float = None,
):
    try:

        if order_type == ORDER_TYPE_MARKET:

            response = place_market_order(
                symbol,
                side,
                quantity,
            )

        elif order_type == ORDER_TYPE_LIMIT:

            response = place_limit_order(
                symbol,
                side,
                quantity,
                price,
            )

        else:
            raise ValueError("Unsupported order type.")

        sleep(1)

        updated_order = get_order(
            symbol,
            response["orderId"],
        )

        logger.info(f"Updated Order Status | {updated_order}")

        return format_order_response(updated_order)

    except BinanceOrderException as e:

        logger.error(f"Binance Order Error | {e}")
        raise

    except BinanceAPIException as e:

        logger.error(f"Binance API Error | {e}")
        raise

    except Exception as e:

        logger.error(f"Unexpected Error | {e}")
        raise