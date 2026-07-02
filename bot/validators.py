from binance.enums import (
    SIDE_BUY,
    SIDE_SELL,
    ORDER_TYPE_MARKET,
    ORDER_TYPE_LIMIT,
)


def validate_side(side: str):

    side = side.upper()

    if side == "BUY":
        return SIDE_BUY

    if side == "SELL":
        return SIDE_SELL

    raise ValueError(
        "Invalid side. Choose BUY or SELL."
    )


def validate_order_type(order_type: str):

    order_type = order_type.upper()

    if order_type == "MARKET":
        return ORDER_TYPE_MARKET

    if order_type == "LIMIT":
        return ORDER_TYPE_LIMIT

    raise ValueError(
        "Invalid order type. Choose MARKET or LIMIT."
    )


def validate_quantity(quantity):

    quantity = float(quantity)

    if quantity <= 0:
        raise ValueError(
            "Quantity must be greater than zero."
        )

    return quantity


def validate_price(price):

    if price is None:
        raise ValueError(
            "Price is required for LIMIT orders."
        )

    price = float(price)

    if price <= 0:
        raise ValueError(
            "Price must be greater than zero."
        )

    return price