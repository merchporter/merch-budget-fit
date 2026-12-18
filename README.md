# How many branded notebooks fit a fixed merch budget?

The team needs one notebook for each of 30 speakers. A $400 limit covers the goods and US shipping before tax. The print shop can sell fewer notebooks, but handing out 19 at a meeting of 30 would create a problem.

Use [MerchPorter](https://merchporter.com/) to distinguish the largest affordable count from a plan that serves everyone.

## Try this with an agent

> Estimate 30 white spiral notebooks in one shipment to ZIP 02139. With a $400 ceiling, how many fit and how many speakers would go without? Keep the original headcount.

## How it works

The [order optimizer](https://merchporter.com/docs#optimize) accepts `optimize_order` or `POST /v1/optimize`. The example uses one SKU and color, with `sizes: {"OS": 30}` and `budgetCents: 40000`. Preserve the ZIP as text.

1. Use the original total to calculate the full-group budget gap.
2. Read `budgetFit.maximum` for the affordable count. Price breaks and shipping make division by a single advertised unit price unreliable.
3. Calculate unmet demand against the original 30. Leave quantities alone when presenting options.

## Run the example

Python 3.10 or later, standard library only. From the repository directory run the following commands.

```sh
python example.py
python test_example.py
```

The recorded US estimate was $580.30 for all 30. The ceiling covered 19 notebooks for $398.70. The buyer needed another $180.30 for the original plan or a different product for the full group. The sample has no arrival deadline.

## Reproduce the request

Run `python example.py --live` to send the fixed example below to `merchporter.com`. The default run reads `fixtures.json` offline. The live example requires no API key and makes no purchase.

```text
POST /v1/optimize
{
  "zip": "02139",
  "items": [
    {
      "sku": "notebook",
      "color": "White",
      "sizes": {
        "OS": 30
      }
    }
  ],
  "budgetCents": 40000
}
```

Check current [bulk merch costs](https://merchporter.com/bulk-merch-costs) before quoting a buyer. To preserve headcount, show [one-size alternatives](https://github.com/merchporter/conference-swag-shortlist) for review.

---

Published by MerchPorter · Agent examples · 08 / 10 · API sample checked December 18, 2026. Offline data is illustrative.
