from currency import inr_to_usd

def test_inr_to_usd():
    assert inr_to_usd(98) == 1.0
    assert inr_to_usd(196) == 2.0
    assert inr_to_usd(0) == 0.0
