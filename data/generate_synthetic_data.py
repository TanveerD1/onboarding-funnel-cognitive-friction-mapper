"""Deterministic synthetic generator for 25,000 timestamped clickstream event
sequences across a 7-step SaaS/fintech onboarding funnel with deliberate
cognitive-friction backward loops (Step 4 -> Step 2) and dwell-time spikes.
"""

from __future__ import annotations

from datetime import datetime, timedelta
from pathlib import Path
import numpy as np
import pandas as pd


STEPS: list[str] = [
    "S1_Landing",
    "S2_Account_Info",
    "S3_Email_Verify",
    "S4_KYC_Doc_Upload",
    "S5_Bank_Link",
    "S6_First_Action",
    "S7_Activated",
]

# Ground-truth Markov transition probabilities from each active state
TRANSITIONS: dict[str, dict[str, float]] = {
    "S1_Landing": {"S2_Account_Info": 0.84, "DROP_OFF": 0.16},
    "S2_Account_Info": {"S3_Email_Verify": 0.82, "S1_Landing": 0.05, "DROP_OFF": 0.13},
    "S3_Email_Verify": {"S4_KYC_Doc_Upload": 0.85, "S2_Account_Info": 0.04, "DROP_OFF": 0.11},
    # Deliberate cognitive-friction bottleneck at Step 4 (high backward loop to S2 + drop-off)
    "S4_KYC_Doc_Upload": {
        "S5_Bank_Link": 0.44,
        "S2_Account_Info": 0.24,
        "S3_Email_Verify": 0.08,
        "DROP_OFF": 0.24,
    },
    "S5_Bank_Link": {"S6_First_Action": 0.78, "S4_KYC_Doc_Upload": 0.07, "DROP_OFF": 0.15},
    "S6_First_Action": {"S7_Activated": 0.90, "S5_Bank_Link": 0.03, "DROP_OFF": 0.07},
}

MEAN_DWELL_SECONDS: dict[str, float] = {
    "S1_Landing": 22.0,
    "S2_Account_Info": 58.0,
    "S3_Email_Verify": 34.0,
    "S4_KYC_Doc_Upload": 168.0,  # Major dwell-time spike
    "S5_Bank_Link": 64.0,
    "S6_First_Action": 49.0,
    "S7_Activated": 18.0,
}


def generate_clickstream_events(n_sessions: int = 25000, seed: int = 42) -> pd.DataFrame:
    """Simulate 25,000 user onboarding sessions with transitions and timestamps."""
    rng = np.random.default_rng(seed)
    np.random.seed(seed)

    base_start = datetime(2026, 9, 1, 8, 0, 0)
    # Pre-unpack transition dicts for speed
    trans_arrays: dict[str, tuple[list[str], np.ndarray]] = {
        k: (list(v.keys()), np.array(list(v.values()), dtype=float))
        for k, v in TRANSITIONS.items()
    }

    records: list[dict[str, object]] = []
    # Also simulate fast vectorized-like loop
    for s_idx in range(1, n_sessions + 1):
        session_id = f"SES_{s_idx:06d}"
        channel = "Mobile" if rng.random() < 0.64 else "Desktop"
        cur_time = base_start + timedelta(minutes=int(rng.integers(0, 60 * 24 * 30)))
        cur_state = "S1_Landing"
        step_order = 1

        for _ in range(14):  # Guard max loops per session
            dwell = float(np.clip(rng.gamma(shape=2.6, scale=MEAN_DWELL_SECONDS[cur_state] / 2.6), 4.0, 900.0))
            if channel == "Mobile" and cur_state == "S4_KYC_Doc_Upload":
                dwell *= 1.18  # Mobile camera/ID upload friction

            next_states, probs = trans_arrays[cur_state]
            next_state = str(rng.choice(next_states, p=probs))

            records.append({
                "session_id": session_id,
                "step_order": step_order,
                "from_state": cur_state,
                "to_state": next_state,
                "dwell_seconds": round(dwell, 1),
                "device": channel,
                "event_timestamp": cur_time.isoformat(timespec="seconds"),
            })

            if next_state in ("S7_Activated", "DROP_OFF"):
                break
            cur_state = next_state
            cur_time += timedelta(seconds=int(dwell))
            step_order += 1

    return pd.DataFrame(records)


def main() -> None:
    data_dir = Path(__file__).resolve().parent
    data_dir.mkdir(parents=True, exist_ok=True)

    df = generate_clickstream_events(n_sessions=25000, seed=42)
    out_path = data_dir / "onboarding_clickstream_events.csv"
    df.to_csv(out_path, index=False)

    n_activated = int((df["to_state"] == "S7_Activated").sum())
    print(f"Saved {len(df):,} clickstream transitions across 25,000 sessions to {out_path}")
    print(f"End-to-end activation rate: {n_activated / 25000:.2%}")


if __name__ == "__main__":
    main()
