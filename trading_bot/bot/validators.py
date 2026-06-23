import logging

logger = logging.getLogger("trading_bot")

def get_valid_symbols(client) -> list:

 #  Connect to Binance and downloads list of all currently tradable coins
    try:
        exchange_info = client.futures_exchange_info()
        # extract the coin names
        valid_symbols = [market['symbol'] for market in exchange_info['symbols']]
        return valid_symbols
    except Exception as e:
        logger.error(f"Failed to fetch live symbols: {e}")
        return []

def validate_order_input(symbol: str, side: str, quantity: float, valid_symbols: list) -> bool:
 
 #   Check if the user's requested order makes logical sense before sending it.

    try:
        # Check Symbol against the live Binance list
        if not isinstance(symbol, str) or symbol not in valid_symbols:
            logger.warning(f"Validation failed: '{symbol}' does not exist on Binance.")
            return False
            
        # Check Side
        side = str(side).upper()
        if side not in ["BUY", "SELL"]:
            logger.warning(f"Validation failed: Side must be 'BUY' or 'SELL', got '{side}'")
            return False
            
        # Check Quantity
        quantity = float(quantity)
        if quantity <= 0:
            logger.warning(f"Validation failed: Quantity must be > 0, got {quantity}")
            return False
            
        return True

    except ValueError:
        logger.warning("Validation failed: Quantity must be a valid number.")
        return False
    except Exception as e:
        logger.error(f"Unexpected validation error: {str(e)}")
        return False