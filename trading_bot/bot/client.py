import logging
from binance.client import Client
from binance.exceptions import BinanceAPIException

logger = logging.getLogger("trading_bot")

class BinanceFuturesClient:
    #A wrapper for the Binance USDT-M Futures API.

    def __init__(self, api_key: str, secret_key: str, testnet: bool = True):
        if not api_key or not secret_key:
            raise ValueError("CRITICAL: API Key and Secret Key must be provided.")

        self.api_key = api_key
        self.secret_key = secret_key
        self.testnet = testnet
        self.client = None

        self._connect()

    def _connect(self):
        try:
            self.client = Client(self.api_key, self.secret_key, testnet=self.testnet)
            
            # Testnet Base URL
            if self.testnet:
                self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
            # Ping the Futures server to test the handshake
            self.client.futures_ping()

        except BinanceAPIException as e:
            logger.error(f"Binance API Exception: {e.message} (Code {e.code})")
            raise
        except Exception as e:
            logger.error(f"Failed to establish API connection: {str(e)}")
            raise

    def get_account_summary(self) -> dict:
        #verify trading capability.
        try:
            account_data = self.client.futures_account()
            
            # Find USDT
            usdt_asset = next(
                (item for item in account_data["assets"] if item["asset"] == "USDT"), 
                None
            )

            balance = usdt_asset["walletBalance"] if usdt_asset else "0.00"
            return {"status": "Connected", "USDT_Balance": float(balance)}

        except Exception as e:
            logger.error(f"Error fetching account summary: {str(e)}")
            raise