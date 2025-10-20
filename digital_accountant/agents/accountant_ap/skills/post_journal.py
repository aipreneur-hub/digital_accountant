def post_to_ledger(invoice: dict):
    """Simulate ERP journal posting."""
    print(f"🧾 Posting journal for {invoice['vendor']['name']} amount: {invoice['amount']}")
