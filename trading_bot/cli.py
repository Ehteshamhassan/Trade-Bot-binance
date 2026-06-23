import os
import sys
from dotenv import load_dotenv
from binance.client import Client
from bot.orders import OrderManager
from bot.logging_config import setup_logger
from bot.validators import validate_order_input, get_valid_symbols

def main():
    #  Initialize Logger
    logger = setup_logger()
    logger.info("Initializing Trading Bot CLI...")

    #  Load Credentials
    load_dotenv()
    api_key = os.getenv("BINANCE_API_KEY")
    secret_key = os.getenv("BINANCE_SECRET_KEY")

    if not api_key or not secret_key:
        print("\n!!! CRITICAL ERROR: API keys missing from .env file.")
        logger.error("Startup failed: API keys missing.")
        sys.exit(1)

    #  Connect to Binance 
    print("\n Connecting to Binance Demo Network...")
    try:
        client = Client(api_key, secret_key, testnet=True)
        # Force route to the modern API
        client.FUTURES_URL = "https://demo-fapi.binance.com/fapi"
        
        # verify keys are valid 
        client.futures_account()
        print(" Connected Successfully!\n")
        valid_symbols = get_valid_symbols(client)
        print(f" Loaded {len(valid_symbols)} valid trading pairs.\n")    
    except Exception as e:
        print(f" Connection Failed: {e}")
        logger.error(f"Connection Failed: {str(e)}")
        sys.exit(1)

    order_engine = OrderManager(client)

    # Command Line Interface(CLI)
    while True:
        print("=-" * 25)
        print("BINANCE FUTURES TRADING BOT (DEMO)")
        print("=-" * 25)
        print("Type 'exit' at any time to quit.\n")

        symbol = input("Enter pair (e.g., BTCUSDT): ").strip().upper()
        if symbol == 'EXIT': break

        side = input("Enter side (BUY or SELL): ").strip().upper()
        if side == 'EXIT': break

        order_type = input("Enter order type (MARKET or LIMIT): ").strip().upper()
        if order_type == 'EXIT': break
        
        # Default price = 0 for MARKET orders
        price_input = "0"
        if order_type == 'LIMIT':
            price_input = input("Enter price for LIMIT order: ").strip()
            if price_input.upper() == 'EXIT': break

        quantity_input = input("Enter quantity (e.g., 0.001): ").strip()
        if quantity_input.upper() == 'EXIT': break

        # Validation 
        print("\n Validating order...")
        if not validate_order_input(symbol, side, quantity_input, valid_symbols):
            print(" Invalid input! Please check your values and try again.\n")
            continue
            
        if order_type not in ['MARKET', 'LIMIT']:
            print(" Invalid order type! Must be MARKET or LIMIT.\n")
            continue

        quantity = float(quantity_input)
        price = float(price_input)

        # Final Confirmation
        if order_type == 'MARKET':
            confirm = input(f" Are you sure you want to {side} {quantity} {symbol} at MARKET price? (Y/N): ").strip().upper()
        else:
            confirm = input(f" Are you sure you want to {side} {quantity} {symbol} at LIMIT price ${price}? (Y/N): ").strip().upper()
            
        if confirm != 'Y':
            print(" Order cancelled.\n")
            continue

        # Execution
        try:
            print(f"\n Executing {order_type} {side} order...")
            if order_type == 'MARKET':
                order_data = order_engine.place_market_order(symbol, side, quantity)
            else:
                order_data = order_engine.place_limit_order(symbol, side, quantity, price)
            
            print("\n ORDER PLACED SUCCESSFULLY!")
            print(f"Order ID:  {order_data.get('orderId')}")
            print(f"Status:    {order_data.get('status')}")
            # Limit orders might not fill instantly, so avgPrice might be 0
            if order_data.get('avgPrice') and float(order_data.get('avgPrice')) > 0:
                print(f"Avg Price: ${order_data.get('avgPrice')}")
            print("\n")
            
        except Exception as e:
            print(f"\n ORDER FAILED: {e}\n")

    print("\n Exiting Trading Bot. Session logged successfully.")
    logger.info("Bot gracefully shut dow :)")

if __name__ == "__main__":
    main()