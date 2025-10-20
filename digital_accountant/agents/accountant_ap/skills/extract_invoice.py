def extract_invoice_data(file_path: str) -> dict:
    """Mock invoice extraction."""
    print(f"📄 Extracting invoice from {file_path}")
    return {
        "vendor": {"name": "ACME Ltd", "trust_score": 0.9},
        "amount": 3200,
        "vat": 18,
        "currency": "TRY",
    }
