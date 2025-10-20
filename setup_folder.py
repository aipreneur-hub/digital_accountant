import os

# --- Define folder structure ---
structure = {
    "digital_accountant": {
        "decision_projects": {
            "approve_invoice.yaml": """\
project_id: approve_invoice
description: "Auto-approve invoices below ₺5,000 if trusted vendor and compliant."
inputs: [vendor, amount, vat, currency]
filters: [policy_filter, bias_filter, risk_filter]
decision_logic:
  - if: amount < 5000 and vendor.trust_score > 0.8
    then: approve
  - else: hold
roi_metrics:
  cost_saved_per_auto_approval: 2.5
  accuracy_weight: 0.9
feedback_rules:
  update_threshold_if_hitl_overrides: 3
""",
            "reconcile_bank.yaml": """\
project_id: reconcile_bank
description: "Auto-match payments with invoices based on reference and amount."
inputs: [bank_txn, invoice_list]
filters: [policy_filter, risk_filter]
decision_logic:
  - if: bank_txn.reference in invoice_list and abs(bank_txn.amount - invoice_list[bank_txn.reference].amount) < 1
    then: reconcile
  - else: flag_for_review
roi_metrics:
  time_saved_per_txn: 0.5
  accuracy_weight: 0.95
feedback_rules:
  recheck_if_discrepancy_overrides: 2
""",
            "submit_vat.yaml": """\
project_id: submit_vat
description: "Auto-submit VAT return if all invoices are reconciled and validated."
inputs: [vat_summary, invoices]
filters: [policy_filter]
decision_logic:
  - if: vat_summary.total_due >= 0 and all(invoice.validated for invoice in invoices)
    then: submit
  - else: escalate
roi_metrics:
  process_efficiency_gain: 3.0
  accuracy_weight: 0.97
feedback_rules:
  audit_if_override_count: 2
"""
        },
        "agents": {
            "accountant_ap": {
                "agent.py": """\
from digital_workforce.core.cognitive_graph import run_cycle

def run_accounting_agent():
    inputs = {
        "project_id": "approve_invoice",
        "vendor": {"name": "ACME Ltd", "trust_score": 0.9, "is_new": False},
        "amount": 3200,
        "vat": 18,
        "currency": "TRY",
        "journal_payload": {"lines": [{"account": "740.100", "debit": 3200, "credit": 0}]}
    }

    state = run_cycle(inputs)
    print("Decision:", state.decision)
    print("Outcome:", state.outcome)

if __name__ == "__main__":
    run_accounting_agent()
"""
            }
        },
        "main.py": """\
from agents.accountant_ap.agent import run_accounting_agent

if __name__ == "__main__":
    print("🚀 Starting Digital Accountant")
    run_accounting_agent()
"""
    }
}


def create_structure(base_path: str = "."):
    for root, items in structure.items():
        create_subtree(os.path.join(base_path, root), items)
    print("✅ digital_accountant structure created successfully.")


def create_subtree(path, tree):
    os.makedirs(path, exist_ok=True)
    for name, content in tree.items():
        full_path = os.path.join(path, name)
        if isinstance(content, dict):
            create_subtree(full_path, content)
        else:
            with open(full_path, "w", encoding="utf-8") as f:
                f.write(content.strip() + "\n")


if __name__ == "__main__":
    create_structure()
