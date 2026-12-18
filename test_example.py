"""Check the recorded example and a changed buyer condition. No network access."""

from example import sample, summarize


def test_example():
    data = sample()
    out = summarize(data)
    assert (out["headcount"], out["affordable"], out["short_by"]) == (30, 19, 11)
    assert out["original_gap_cents"] == 18030
    data[0]["budgetFit"]["maximum"] = 0
    assert summarize(data)["short_by"] == 30
    data[0]["budgetFit"] = None
    assert "ask" in summarize(data)["next"]


if __name__ == "__main__":
    test_example()
    print("Checks passed.")
