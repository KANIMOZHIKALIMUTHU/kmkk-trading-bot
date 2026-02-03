import logging
from .client import get_client
from .validators import validate_inputs

logger = logging.getLogger('TradingBot')

def place_order(symbol, side, order_type, quantity, price=None):
    validate_inputs(symbol, side, order_type, quantity, price)
    
    client = get_client()
    
    params = {
        'symbol': symbol,
        'side': side,
        'type': order_type,
        'quantity': quantity
    }
    if order_type == 'LIMIT':
        params['price'] = price
        params['timeInForce'] = 'GTC'
    
    logger.info(f"Order request: {params}")
    
    try:
        # ✅ CORRECT METHOD: futures_create_order (NOT new_order)
        response = client.futures_create_order(**params)
        logger.info(f"Order response: {response}")
        return response
    except Exception as e:
        logger.error(f"API error: {str(e)}")
        raise
