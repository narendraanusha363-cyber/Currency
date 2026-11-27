from currency import inr_to_usd, usd_to_inr

def test_inr_to_usd():
    assert inr_to_usd(98) == 1.0
    assert inr_to_usd(196) == 2.0
    assert inr_to_usd(0) == 0.0

def test_usd_to_inr():
    assert usd_to_inr(1) == 98.0
    assert usd_to_inr(2) == 196.0
    assert usd_to_inr(0) == 0.0
