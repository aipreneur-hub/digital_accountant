import os
from dotenv import load_dotenv
from agents.accountant_ap.agent import AccountantAgent

load_dotenv()

if __name__ == "__main__":
    print("🚀 Starting Digital Accountant powered by BizRobot")

    agent = AccountantAgent()
    invoice_file = "data/invoice_001.pdf"
    agent.handle_invoice(invoice_file)
