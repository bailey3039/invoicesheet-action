import subprocess, csv, sys
subprocess.run([sys.executable, "extract_invoice.py", "sample/sample-invoice.txt", "/tmp/t924/test/out.csv"], check=True)
row = list(csv.DictReader(open("/tmp/t924/test/out.csv")))[0]
expected = {"invoice_number": "INV-2026-0042", "date": "2026-12-01", "vendor": "Acme Office Supplies Ltd", "total": "179.50", "currency": "USD"}
assert row == expected, (row, expected)
print("PASS", row)
