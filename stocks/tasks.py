from celery import shared_task

@shared_task(bind=True, autoretry_for=(Exception,), retry_kwargs={"max_retries": 3, "countdown": 5})
def fetch_stock_price(self, symbol):
    print(f"Fetching price for {symbol}")
    return {"symbol": symbol, "price": 100}
