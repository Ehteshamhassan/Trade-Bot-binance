import logging
from binance.exceptions import BinanceAPIException

logger = logging.getLogger("trading_bot")

class OrderManager:
    #Handles the execution of trades on Binance Futures.
    def place_limit_order(self, symbol: str, side: str, quantity: float, price: float) -> dict:
        
        #Executes a limit order at a specific price.

        try:
            logger.info(f"Attempting to place LIMIT {side} order for {quantity} {symbol} at ${price}...")
            
            side = side.upper()
            if side not in ['BUY', 'SELL']:
                raise ValueError("Order side must be 'BUY' or 'SELL'")

            response = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side,
                type='LIMIT',
                timeInForce='GTC',  # Good Till Canceled
                quantity=quantity,
                price=price
            )
            
            logger.info(f"SUCCESS: Limit Order ID {response.get('orderId')} placed.")
            return response

        except BinanceAPIException as e:
            logger.error(f"Failed to place limit order: {e.message} (Code {e.code})")
            raise
        except Exception as e:
            logger.error(f"Unexpected error placing limit order: {str(e)}")
            raise
    def __init__(self, client):
        self.client = client

    def place_market_order(self, symbol: str, side: str, quantity: float) -> dict:
    
        #Executes a market order at the current best available price.

        try:
            logger.info(f"Attempting to place MARKET {side} order for {quantity} {symbol}...")
            
            # strictly uppercase
            side = side.upper()
            if side not in ['BUY', 'SELL']:
                raise ValueError("Order side must be 'BUY' or 'SELL'")

            response = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side,
                type='MARKET',
                quantity=quantity
            )
            
            logger.info(f"SUCCESS: Order ID {response.get('orderId')} filled.")
            return response

        except BinanceAPIException as e:
            logger.error(f"Failed to place order: {e.message} (Code {e.code})")
            raise
        except Exception as e:
            logger.error(f"Unexpected error placing order: {str(e)}")
            raise