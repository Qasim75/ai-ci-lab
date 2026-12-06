import pytest

from app.orders import calculate_order_total, parse_orders


@pytest.mark.core
def test_parse_valid_orders_core() -> None:
    raw = [
        {"id": "ORD-1", "item": "Keyboard", "quantity": 2, "unit_price": 45.5},
        {"id": "ORD-2", "item": "Mouse", "quantity": 1, "unit_price": 25.0},
    ]
    result = parse_orders(raw)
    assert len(result) == 2
    assert result[0]["total"] == 91.0
    assert result[1]["total"] == 25.0


@pytest.mark.core
def test_calculate_order_total_core() -> None:
    raw = [
        {
            "id": "ORD-10",
            "item": "Monitor",
            "quantity": 2,
            "unit_price": 150.0,
        },
    ]
    parsed = parse_orders(raw)
    assert calculate_order_total(parsed) == 300.0


def test_parse_orders_invalid_quantity() -> None:
    raw = [
        {"id": "ORD-3", "item": "USB Cable", "quantity": 0, "unit_price": 10.0}
    ]
    with pytest.raises(ValueError):
        parse_orders(raw)


def test_parse_orders_negative_price() -> None:
    raw = [
        {"id": "ORD-4", "item": "Desk Mat", "quantity": 1, "unit_price": -5.0}
    ]
    with pytest.raises(ValueError):
        parse_orders(raw)


def test_parse_orders_invalid_type() -> None:
    with pytest.raises(TypeError):
        parse_orders("not-a-list")  # type: ignore[arg-type]
