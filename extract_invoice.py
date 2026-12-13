#!/usr/bin/env python3
"""InvoiceSheet Action (lite): extract invoice fields from a single text-based PDF, .txt or .csv file.
Lite boundaries: single file only, no OCR, scanned/image PDFs are not supported.
This is not the full $29 InvoiceSheet batch PDF-to-Excel product."""
import argparse, csv, re, sys
from pathlib import Path

def read_text(path):
    p = Path(path)
    suffix = p.suffix.lower()
    if suffix == ".pdf":
        try:
            from pypdf import PdfReader
        except ImportError:
            try:
                from PyPDF2 import PdfReader
            except ImportError:
                sys.exit("pypdf is required for PDF input: pip install pypdf")
        return "\n".join((page.extract_text() or "") for page in PdfReader(str(p)).pages)
    return p.read_text(encoding="utf-8", errors="replace")

def first(patterns, text):
    for pat in patterns:
        m = re.search(pat, text, re.I | re.M)
        if m:
            return m.group(1).strip()
    return ""

def extract(text):
    currency = first([r"\b(USD|EUR|GBP|CNY|JPY|AUD|CAD)\b"], text)
    total = first([
        r"(?:grand\s+total|total\s+due|amount\s+due|balance\s+due|total)\s*[:\-]?\s*(?:USD|EUR|GBP|CNY|JPY|AUD|CAD|\$|€|£|¥)?\s*([0-9][0-9,]*\.[0-9]{2})",
    ], text)
    if not currency:
        sym = first([r"(?:total|amount\s+due)[^\n]*?(\$|€|£|¥)"], text)
        currency = {"$": "USD", "€": "EUR", "£": "GBP", "¥": "CNY"}.get(sym, "")
    return {
        "invoice_number": first([r"invoice\s*(?:no\.?|number|#)\s*[:\-]?\s*([A-Za-z0-9][A-Za-z0-9\-_/]*)"], text),
        "date": first([r"(?:invoice\s+date|date)\s*[:\-]?\s*([0-9]{4}-[0-9]{2}-[0-9]{2}|[0-9]{1,2}/[0-9]{1,2}/[0-9]{2,4})"], text),
        "vendor": first([r"(?:vendor|seller|from|billed\s+by)\s*[:\-]\s*(.+)"], text),
        "total": total.replace(",", ""),
        "currency": currency,
    }

def main():
    ap = argparse.ArgumentParser(description="Extract invoice fields (lite, single file, no OCR)")
    ap.add_argument("input_path")
    ap.add_argument("output_path", nargs="?", default="invoice-summary.csv")
    args = ap.parse_args()
    fields = extract(read_text(args.input_path))
    with open(args.output_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["invoice_number", "date", "vendor", "total", "currency"])
        w.writeheader(); w.writerow(fields)
    print(fields)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
