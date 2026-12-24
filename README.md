# Onboarding Funnel Cognitive Friction Mapper

[![Launch Live Interactive Dashboard](https://img.shields.io/badge/Live_Dashboard-Launch_Interactive-0284C7?style=for-the-badge)](https://tanveerd1.github.io/onboarding-funnel-cognitive-friction-mapper/)

**Portfolio Hub:** [tanveerd1.github.io](https://tanveerd1.github.io/) · **Flagship SaaS:** [BehaviorOS](https://github.com/TanveerD1/behavior-os-engine) · **Source:** [github.com/TanveerD1/onboarding-funnel-cognitive-friction-mapper](https://github.com/TanveerD1/onboarding-funnel-cognitive-friction-mapper)

**Discrete-Time Markov Chain Flow Diagnostics, Backward-Loop Detection, and Shannon Hesitation Entropy for SaaS & Mobile Fintech Growth Teams**

---

## Business Problem

Standard linear funnel dashboards (Step 1 → Step 2 → … → Activated) only count *where* users exit—they are blind to **indecision loops**, **re-work**, and **cognitive overload**. When users bounce backward from `KYC Document Upload` to `Account Info`, linear analytics misattribute the resulting abandonment while product teams redesign the wrong screen.

This pipeline models the full non-linear clickstream graph as a **discrete-time Markov Chain** to rank the single highest-ROI bottleneck driving confusion and drop-off.

---

## Behavioral & Statistical Methodology

1. **Discrete-Time Markov Transition Matrix:** Estimates empirical transition probabilities $P(S_{t+1} = j \mid S_t = i)$ across 6 active onboarding stages plus two absorbing states (`S7_Activated`, `DROP_OFF`).
2. **Hesitation Entropy (Shannon Entropy):** Quantifies branching uncertainty at every step:
   $$H(S_i) = -\sum_{j} p_{ij} \log_2 p_{ij}$$
   High entropy flags screens where users lose directional certainty rather than progressing linearly.
3. **Backward-Loop Rate & Dwell-Time Spike Detection:** Measures the exact share of transitions regressing to an earlier onboarding stage alongside median dwell time.
4. **Composite Friction Priority Score:** Ranks onboarding screens by weighted entropy, backward-loop rate, direct drop-off rate, and dwell-time drag.

---

## Simulated ROI Results

Evaluated on 25,000 onboarding sessions across 7 steps:

- **Pinpoints the Hidden Bottleneck:** Automatically isolates **`S4_KYC_Doc_Upload`** as the #1 friction hotspot—flagged simultaneously by peak Shannon hesitation entropy, elevated backward-loop regression (`S4 → S2`), and multi-minute dwell-time spikes.
- **Quantified Activation Lift:** Reducing drop-off and hesitation loops at the top-ranked step delivers substantial end-to-end activation gains without touching unrelated funnel screens.
- **Interactive Stakeholder Alignment:** Generates an executive-ready Sankey flow diagram highlighting forward paths, hesitation loops, and drop-offs at a glance.

*(Exact numbers are regenerated into `outputs/summary_metrics.json` and `outputs/summary_report.md`.)*

---

## Visual Results

Static publication-grade charts are exported for native GitHub rendering (interactive Plotly HTML counterparts are also available inside `outputs/`).

### Onboarding Funnel Flow & Backward Hesitation Loops

![Onboarding Funnel Flow Diagram Highlighting S4 to S2 Backward Hesitation Loop](outputs/onboarding_sankey_flow.png)

### Markov Transition Matrix & Shannon Hesitation Entropy

![Markov Chain Transition Matrix and Step-Level Hesitation Entropy](outputs/transition_entropy_heatmap.png)

---

## Architecture Diagram

```mermaid
flowchart LR
    A["Clickstream Events CSV\n(25,000 Sessions × 7 Steps)"] --> B["Markov Chain\nTransition Matrix"]
    B --> C["Absorbing State Analysis\n(Activated vs. Drop-Off)"]
    B --> D["Shannon Hesitation Entropy\n& Backward-Loop Rate"]
    D --> E["Composite Friction\nROI Ranking"]
    B --> F["onboarding_sankey_flow.html"]
    E --> G["transition_entropy_heatmap.html\n& step_friction_rankings.csv"]
    E --> H["summary_metrics.json &\nsummary_report.md"]
```

---

## Data Provenance, Assumptions & Limitations

- **Data Provenance:** All reported metrics, Sankey flows, transition matrices, and friction rankings are generated from a deterministic synthetic clickstream dataset (`data/generate_synthetic_data.py`, `seed=42`; 25,000 simulated onboarding sessions across 7 steps)—**not** proprietary product-analytics or mobile fintech event logs.
- **Key Statistical Assumptions:**
  - **First-Order Markov (Memoryless) Property:** Transition probabilities $P(S_{t+1} = j \mid S_t = i)$ depend only on the current screen, ignoring full prior path history, repeat-attempt count, and latent user intent (e.g., whether a user visiting `S2` for the third time behaves differently from a first-time visitor).
  - **Session Timeout & Truncation Bias:** Events cut off by fixed inactivity windows or browser backgrounding are collapsed into `DROP_OFF`, potentially inflating abandonment rates for asynchronous steps like KYC document capture where users leave to photograph IDs and return in a new session.
  - **Channel & Cohort Homogeneity:** Aggregating all traffic into a single transition matrix assumes static transition probabilities across acquisition channels, device types, geographies, and user tenure; Simpson's paradox can mask localized bottlenecks unless flows are segmented.
- **Before Production Deployment:**
  - Validate event-tracking schema completeness, deduplication, and cross-session identity stitching on live telemetry; run segmented matrices (paid vs. organic, iOS vs. Android, new vs. returning) and compare first-order vs. higher-order/time-aware dwell models.
  - Pair high-entropy screen flags with qualitative session replays or usability interviews and obtain product/UX sign-off before prioritizing costly onboarding redesigns.

---

## Quickstart Commands

```powershell
# 1. Install CPU-only dependencies
pip install -r requirements.txt

# 2. Generate deterministic synthetic clickstream dataset (seed=42)
python data/generate_synthetic_data.py

# 3. Run Markov Chain entropy & Sankey funnel mapper
python src/pipeline.py
```

**Generated Artifacts (`outputs/`):**
- `onboarding_sankey_flow.html` — Interactive Sankey diagram exposing backward hesitation loops.
- `transition_entropy_heatmap.html` — Markov probability matrix paired with Shannon entropy rankings.
- `markov_transition_matrix.csv` & `step_friction_rankings.csv` — Tabular transition and bottleneck metrics.
- `summary_metrics.json` & `summary_report.md` — Executive summary metrics.
