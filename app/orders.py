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

# comment line 1
# comment line 2
# comment line 3
# comment line 4
# comment line 5
# comment line 6
# comment line 7
# comment line 8
# comment line 9
# comment line 10
# comment line 11
# comment line 12
# comment line 13
# comment line 14
# comment line 15
# comment line 16
# comment line 17
# comment line 18
# comment line 19
# comment line 20
# comment line 21
# comment line 22
# comment line 23
# comment line 24
# comment line 25
# comment line 26
# comment line 27
# comment line 28
# comment line 29
# comment line 30
# comment line 31
# comment line 32
# comment line 33
# comment line 34
# comment line 35
# comment line 36
# comment line 37
# comment line 38
# comment line 39
# comment line 40
# comment line 41
# comment line 42
# comment line 43
# comment line 44
# comment line 45
# comment line 46
# comment line 47
# comment line 48
# comment line 49
# comment line 50
# comment line 51
# comment line 52
# comment line 53
# comment line 54
# comment line 55
# comment line 56
# comment line 57
# comment line 58
# comment line 59
# comment line 60
# comment line 61
# comment line 62
# comment line 63
# comment line 64
# comment line 65
# comment line 66
# comment line 67
# comment line 68
# comment line 69
# comment line 70
# comment line 71
# comment line 72
# comment line 73
# comment line 74
# comment line 75
# comment line 76
# comment line 77
# comment line 78
# comment line 79
# comment line 80
# comment line 81
# comment line 82
# comment line 83
# comment line 84
# comment line 85
# comment line 86
# comment line 87
# comment line 88
# comment line 89
# comment line 90
# comment line 91
# comment line 92
# comment line 93
# comment line 94
# comment line 95
# comment line 96
# comment line 97
# comment line 98
# comment line 99
# comment line 100
# comment line 101
# comment line 102
# comment line 103
# comment line 104
# comment line 105
# comment line 106
# comment line 107
# comment line 108
# comment line 109
# comment line 110
# comment line 111
# comment line 112
# comment line 113
# comment line 114
# comment line 115
# comment line 116
# comment line 117
# comment line 118
# comment line 119
# comment line 120
# comment line 121
# comment line 122
# comment line 123
# comment line 124
# comment line 125
# comment line 126
# comment line 127
# comment line 128
# comment line 129
# comment line 130
# comment line 131
# comment line 132
# comment line 133
# comment line 134
# comment line 135
# comment line 136
# comment line 137
# comment line 138
# comment line 139
# comment line 140
# comment line 141
# comment line 142
# comment line 143
# comment line 144
# comment line 145
# comment line 146
# comment line 147
# comment line 148
# comment line 149
# comment line 150
# comment line 151
# comment line 152
# comment line 153
# comment line 154
# comment line 155
# comment line 156
# comment line 157
# comment line 158
# comment line 159
# comment line 160
# comment line 161
# comment line 162
# comment line 163
# comment line 164
# comment line 165
# comment line 166
# comment line 167
# comment line 168
# comment line 169
# comment line 170
# comment line 171
# comment line 172
# comment line 173
# comment line 174
# comment line 175
# comment line 176
# comment line 177
# comment line 178
# comment line 179
# comment line 180
# comment line 181
# comment line 182
# comment line 183
# comment line 184
# comment line 185
# comment line 186
# comment line 187
# comment line 188
# comment line 189
# comment line 190
# comment line 191
# comment line 192
# comment line 193
# comment line 194
# comment line 195
# comment line 196
# comment line 197
# comment line 198
# comment line 199
# comment line 200
# comment line 201
# comment line 202
# comment line 203
# comment line 204
# comment line 205
# comment line 206
# comment line 207
# comment line 208
# comment line 209
# comment line 210
# comment line 211
# comment line 212
# comment line 213
# comment line 214
# comment line 215
# comment line 216
# comment line 217
# comment line 218
# comment line 219
