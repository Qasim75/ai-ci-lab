from typing import Any


def parse_orders(raw_orders: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Parse and normalize raw order dictionaries."""
    if not isinstance(raw_orders, list):
        raise TypeError("raw_orders must be a list")

    parsed: list[dict[str, Any]] = []
    for order in raw_orders:
        if not isinstance(order, dict):
            raise ValueError("Each order must be a dictionary")

        order_id = str(order["id"]).strip()
        item = str(order["item"]).strip()
        quantity = int(order["quantity"])
        unit_price = float(order["unit_price"])

        if not order_id or not item:
            raise ValueError("Order id and item must be non-empty")
        if quantity <= 0 or unit_price < 0:
            raise ValueError(
                "Quantity must be positive and unit_price non-negative"
            )

        total = round(quantity * unit_price, 2)
        parsed.append(
            {
                "id": order_id,
                "item": item,
                "quantity": quantity,
                "unit_price": unit_price,
                "total": total,
            }
        )

    return parsed


def calculate_order_total(parsed_orders: list[dict[str, Any]]) -> float:
    """Calculate grand total across parsed orders."""
    return round(sum(float(o["total"]) for o in parsed_orders), 2)
