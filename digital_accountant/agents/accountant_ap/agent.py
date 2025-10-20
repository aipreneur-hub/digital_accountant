from bizrobot.core.cognitive_graph import run_cycle
from .skills.extract_invoice import extract_invoice_data
from .skills.validate_policy import validate_invoice_policy
from .skills.post_journal import post_to_ledger

class AccountantAgent:
    """Digital Accountant Agent powered by BizRobot Framework."""

    def __init__(self):
        self.project_id = "approve_invoice"

    def handle_invoice(self, invoice_file: str):
        invoice = extract_invoice_data(invoice_file)
        validate_invoice_policy(invoice)

        inputs = {
            "project_id": self.project_id,
            "vendor": invoice["vendor"],
            "amount": invoice["amount"],
            "vat": invoice["vat"],
        }

        state = run_cycle(inputs)
        print("🧠 Decision:", state.decision)
        print("⚙️ Outcome:", state.outcome)

        if state.decision["action"] == "approve":
            post_to_ledger(invoice)
        else:
            print("🔸 Escalated for review.")

        return state
