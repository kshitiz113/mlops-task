import pandas as pd
from run import compute_rolling_mean, generate_signal

def test_signal_generation():
    df = pd.DataFrame({"close": [1, 2, 3, 4, 5]})
    df = compute_rolling_mean(df, window=2)
    df = generate_signal(df)

    assert "signal" in df.columns
    assert df["signal"].isin([0, 1]).all()