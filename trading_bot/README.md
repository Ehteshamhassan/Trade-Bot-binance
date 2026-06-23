>>Binance Futures Trading Bot (Testnet)

A Python-based command-line trading bot that executes Market and Limit orders on the Binance Futures(USDT-M) network. Built with a modular architecture, robust input validation, and persistent logging.

>>Project Structure

trading_bot/
    bot/
        __init__.py
        client.py          # Binance client wrapper
        orders.py          # order execution logic
        validators.py      # Input validation
        logging_config.py  # .log file configuration
    logs                #Execution logs            
    cli.py              #CLI entry point
    README.md
    requirements.txt       

>>Setup Instructions

>> Configure Environment Variables:**
Create a `.env` file in the root directory and add your Binance Futures Testnet credentials:
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_SECRET_KEY=your_testnet_secret_key_here

>> How to Run Examples

Start the interactive Command Line Interface (CLI):
bash>>  python cli.py


==Example Output (Market Order):==
1. The bot will authenticate and download the live master list of valid trading pairs.
2. Enter the symbol: `BTCUSDT`
3. Enter the side: `BUY`
4. Enter order type: `MARKET`
5. Enter quantity: `0.001`
6. Confirm the order with `Y`. 

All successful trades, invalid inputs, and network errors are automatically recorded in `logs/bot_execution.log`.

>> Assumptions & Design Choices
> **API Wrapper:** Chosen `python-binance` for robust endpoint coverage and built-in signature generation.
> **Network Override:** Designed strictly for the Futures Testnet. The client overrides the default URL to target `https://testnet.binancefuture.com/fapi`.
> **Validation:** Implemented dynamic symbol fetching to validate coin pairs locally before pinging the exchange, reducing unnecessary API calls and potential rate-limiting.
> **Logging:** Utilized Python's `RotatingFileHandler` to cap log sizes at 5MB, ensuring long-term execution stability without memory bloat.