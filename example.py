"""How many branded notebooks fit a fixed merch budget?."""

import argparse
import json
from pathlib import Path
from urllib.request import Request, urlopen

REQUESTS = [
    [
        "/v1/optimize",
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
    ]
]


def summarize(responses):
    result, = responses
    if result["currency"] != "USD" or result["estimateOnly"] is not True:
        raise ValueError("Expected a US estimate")
    original = result["original"]
    fit = result.get("budgetFit")
    if not fit or fit.get("maximum") is None:
        return {"next": "ask for a single product and budget"}
    maximum = fit["maximum"]
    if type(maximum) is not int or maximum < 0:
        raise ValueError("Invalid quantity")
    requested = original["quantity"]
    gap = max(0, original["totalCents"] - result["budgetCents"])
    return {"headcount": requested, "affordable": maximum,
            "short_by": max(0, requested - maximum),
            "original_gap_cents": gap,
            "next": "review options" if gap or maximum < requested
                    else "confirm price, timing and stock"}


def fetch(path, body):
    """Call a fixed public planning route, without sending local files."""
    payload = None if body is None else json.dumps(body).encode("utf-8")
    headers = {"Accept": "application/json, text/event-stream",
               "User-Agent": "MerchPorter-Examples/1.0"}
    if body is not None:
        headers["Content-Type"] = "application/json"
    request = Request("https://merchporter.com" + path, data=payload, headers=headers)
    with urlopen(request, timeout=25) as response:
        return json.load(response)


def sample():
    return json.loads(Path(__file__).with_name("fixtures.json").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="use the fixed public example")
    args = parser.parse_args()
    try:
        data = [fetch(path, payload) for path, payload in REQUESTS] if args.live else sample()
        answer = summarize(data)
    except (ValueError, TypeError, OSError, KeyError, IndexError) as exc:
        parser.exit(1, f"Cannot evaluate the planning response ({type(exc).__name__}). Check the API schema or use the offline example.\n")
    print(json.dumps(answer, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
