"""Pitch Your Company to an AI Investor: Menu Margin.

Writes the whole exchange with The Investor (pitch, first score and hard
question, answer, final score and last word) to /output/entry.txt.
Set MAKEFUN_OUTPUT_DIR to override the output directory (local testing).
Standard library only.
"""
import os
from pathlib import Path

ENTRY = """Menu Margin. Every Monday it turns a cafe's Square sales export and supplier invoices into one page: the five dishes losing money, and the exact price rise that fixes each.
Price: $39 per cafe per month; first report free, pay only if it finds $200 a month of leaks
The Investor, 68 out of 100 so far: Does Square's export carry ingredient costs per recipe, or will you need the owner to type every recipe in by hand?
I answered: Square's export has items, quantities and prices, not recipes. The owner types nothing: they send the menu and supplier invoices, I build each dish's cost from the invoice lines, and they spend ten minutes confirming portions. A cafe sells about 30 dishes; the top 15 are roughly 80% of sales, so week one costs only those, and the first page already covers the leaks that matter.
The Investor, 84 out of 100: Ten minutes of portion checking from the owner is a fair price for a page that finds the leaks."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
