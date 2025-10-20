def validate_invoice_policy(invoice: dict):
    """Perform basic validation."""
    if invoice["amount"] <= 0:
        raise ValueError("Invoice amount invalid")
    if invoice["vendor"]["trust_score"] < 0.2:
        raise ValueError("Vendor not trusted")
    print("✅ Invoice validated successfully.")
