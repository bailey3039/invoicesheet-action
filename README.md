# InvoiceSheet Extract — GitHub Action (Lite)

Extract invoice fields from a **single** invoice file in your workflow and write a summary CSV:
`invoice_number, date, vendor, total, currency`.

**Lite boundaries (honest):** single file per run, text-based PDF (via pypdf) / `.txt` / `.csv` only,
**no OCR** — scanned or image-only PDFs are not supported. This lite Action does not include the full
batch PDF-to-Excel features of the paid InvoiceSheet product.

## Usage

```yaml
name: Extract invoice
on: [workflow_dispatch]
jobs:
  extract:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: bailey3039/invoicesheet-action@v1.0.0
        with:
          input-path: invoices/sample-invoice.txt
          output-path: invoice-summary.csv
      - run: cat invoice-summary.csv
```

## Inputs

| Input | Required | Default | Description |
|---|---|---|---|
| `input-path` | yes | — | Single invoice file (text-based PDF, `.txt` or `.csv`) |
| `output-path` | no | `invoice-summary.csv` | Summary CSV output path |

## Full product

- Free InvoiceSheet web version: https://potentially-jack-250.rehost.page/
- InvoiceSheet full version ($29, batch PDF invoices to Excel): https://payhip.com/b/RpDMK?utm_source=github&utm_medium=action&utm_campaign=gh_action_invoice
- CSV Cleaner + InvoiceSheet bundle ($39): https://bailey3039.gumroad.com/l/pfjeif?utm_source=github&utm_medium=action&utm_campaign=gh_action_invoice

## License

MIT
