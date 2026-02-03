def validate_inputs(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    if not symbol.endswith('USDT'):
        raise ValueError("Symbol must end with USDT (USDT-M futures)")
    if side not in ('BUY', 'SELL'):
        raise ValueError("Side must be BUY or SELL")
    if order_type not in ('MARKET', 'LIMIT'):
        raise ValueError("Type must be MARKET or LIMIT")
    if quantity <= 0:
        raise ValueError("Quantity must be > 0")
    if order_type == 'LIMIT' and (price is None or price <= 0):
        raise ValueError("Price required and > 0 for LIMIT orders")
