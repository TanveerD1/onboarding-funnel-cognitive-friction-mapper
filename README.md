# Onboarding Funnel Cognitive Friction Mapper

[![Launch Live Interactive Dashboard](https://img.shields.io/badge/Live_Dashboard-Launch_Interactive-0284C7?style=for-the-badge)](https://tanveerd1.github.io/onboarding-funnel-cognitive-friction-mapper/)

**Portfolio Hub:** [tanveerd1.github.io](https://tanveerd1.github.io/) · **Flagship SaaS:** [BehaviorOS](https://github.com/TanveerD1/behavior-os-engine) · **Source:** [github.com/TanveerD1/onboarding-funnel-cognitive-friction-mapper](https://github.com/TanveerD1/onboarding-funnel-cognitive-friction-mapper)

**Non-Linear Clickstream Mapping, Hesitation-Loop Detection, and Bottleneck ROI Ranking for SaaS, Fintech, and Mobile Product Teams**

### Quick-Jump Table of Contents
- [2. TL;DR Executive Summary (30-Second Read)](#2-tldr-executive-summary-30-second-read)
- [3. The Real-World Business Problem (In Plain English)](#3-the-real-world-business-problem-in-plain-english)
- [4. The Psychology Behind Human Behavior Here](#4-the-psychology-behind-human-behavior-here)
- [5. Data Science Translated (Zero-Jargon Dictionary)](#5-data-science-translated-zero-jargon-dictionary)
- [6. Step-by-Step Pipeline Walkthrough (Input → Output)](#6-step-by-step-pipeline-walkthrough-input--output)
- [7. Visual Results & "How to Read Every Chart" Guide](#7-visual-results--how-to-read-every-chart-guide)
- [8. Benchmark Results & Concrete ROI Impact](#8-benchmark-results--concrete-roi-impact)
- [9. Data Provenance, Honest Limitations & 3-Command Quickstart](#9-data-provenance-honest-limitations--3-command-quickstart)

---

## 2. TL;DR Executive Summary (30-Second Read)

- **What it is:** A clickstream diagnostic tool that maps every forward step, backward "confusion loop," pause time, and exit in your onboarding flow—so product teams fix the *real* bottleneck instead of guessing.
- **Who it is for:** Product Managers, UX Designers, Fintech/Mobile Growth Leads, and Heads of Activation tired of staring at flat, straight-line funnel bars.
- **What goes in:** One event-level clickstream CSV (`onboarding_clickstream_events.csv` — `119,287` screen-to-screen transitions across `25,000` user sessions).
- **What comes out:** An executive Sankey flow diagram highlighting backward loops, a transition-probability heatmap + hesitation entropy ranking, tabular CSVs, and simulated redesign ROI metrics.
- **Bottom-line business impact:** Pinpoints **`S4_KYC_Doc_Upload`** as the #1 friction hotspot (**32.0% backward-loop rate**, **1.800 bits entropy**, **164.3s median dwell**, **24.3% direct drop-off**); fixing that single screen recovers an estimated **1,678 new activated users (+6.71 pp end-to-end activation lift)**.

---

## 3. The Real-World Business Problem (In Plain English)

Standard product analytics dashboards draw funnels as a simple straight staircase: `Landing → Account Info → Email Verify → KYC Upload → Bank Link → First Action → Activated`.

That picture hides what real people actually do. When a user hits the `KYC Document Upload` screen and realizes their address doesn't match or they forgot which legal name they typed earlier, they **hit the Back button to `Account Info`**, hesitate for nearly 3 minutes, and often give up altogether.

A straight-line funnel misreads that back-and-forth churn—making teams waste months redesigning healthy screens while the **#1 confusion loop** quietly drains thousands of signups every month.

---

## 4. The Psychology Behind Human Behavior Here

Three cognitive patterns explain what shows up in the clickstream:

- **Decision Uncertainty & Hesitation Loops:** When a screen asks for unexpected or high-stakes information (like uploading a government ID) without clear reassurance, users hesitate and bounce backward to double-check earlier entries. That branching chaos registers as high **Shannon entropy**.
- **Cognitive Load & Dwell-Time Drag:** Healthy steps take **19–57 seconds** (`S1`, `S2`, `S3`, `S5`, `S6`). At `S4_KYC_Doc_Upload`, median dwell spikes to **164.3 seconds** (nearly **3×–8× longer**), signaling users are hunting for documents, fighting upload errors, or second-guessing trust/privacy.
- **Sunk-Cost Exhaustion:** Every backward trip (`S4 → S2`) forces users to re-do work they already completed. By the time frustration exceeds motivation, users abandon into `DROP_OFF`—even though `90%` of users who simply make it past `S5` and `S6` happily activate!

---

## 5. Data Science Translated (Zero-Jargon Dictionary)

> **Everyday Analogy:** Think of a standard funnel chart like counting cars entering and leaving a highway—you know how many vanished, not *why*. This tool acts like **overhead traffic-camera footage at a confusing roundabout**: it spots the exact exit where drivers slam the brakes, loop backward, and give up.

| Technical Term | Plain-English Meaning | Why It Matters Financially |
| --- | --- | --- |
| **Discrete-Time Markov Chain** | A step-by-step map showing the exact % chance a user moves from *any* screen to *any* next screen (forward, backward, or out). | Exposes hidden U-turns and rework that straight-line funnels hide. |
| **Absorbing State (`S7_Activated`, `DROP_OFF`)** | A "final destination" screen where a session permanently ends—either success (`Activated`) or abandonment (`DROP_OFF`). | Counts true end-to-end outcomes accurately without double-counting loops. |
| **Shannon Hesitation Entropy (`H`, in bits)** | A `0`-to-high confusion score. `0.0` means everyone takes one clear path; higher bits mean users scatter in multiple directions. | Quantifies **where users feel lost**, even before they quit. |
| **Backward-Loop Rate** | The % of exits from a screen that go **backward** to an earlier step instead of moving forward. | Flags UX rework (missing inline hints, mismatched validation, hidden rules). |
| **Median Dwell Time** | The typical number of seconds spent stuck on a screen (`median` prevents a few abandoned open tabs from skewing the average). | Separates quick decisive clicks from slow, frustrating struggles. |
| **Composite Friction Priority Score** | One single `0–100` ranking blending entropy, backward loops, drop-off rate, and dwell drag. | Hands leadership an unambiguous #1 → #6 engineering backlog. |

---

## 6. Step-by-Step Pipeline Walkthrough (Input → Output)

```mermaid
flowchart LR
    A["Clickstream Events CSV\n(25,000 Sessions · 119,287 Events)"] --> B["Step 1: Markov Chain\nTransition Matrix"]
    B --> C["Step 2: Absorbing States\n(Activated vs. Drop-Off)"]
    B --> D["Step 3: Shannon Entropy,\nBackward Loops & Dwell Time"]
    D --> E["Step 4: Composite Friction\nScore & Fix ROI Simulation"]
    B --> F["onboarding_sankey_flow (.png/.html)"]
    E --> G["transition_entropy_heatmap (.png/.html)\n& step_friction_rankings.csv"]
    E --> H["markov_transition_matrix.csv\nsummary_metrics.json & summary_report.md"]
```

### Exact Input Columns (`data/onboarding_clickstream_events.csv`)
- `session_id` — Unique onboarding attempt ID (`25,000` sessions)
- `step_order` — Sequence number inside the session
- `from_state` — Screen the user just left (`S1_Landing` … `S6_First_Action`)
- `to_state` — Next screen visited (or `S7_Activated` / `DROP_OFF`)
- `dwell_seconds` — Time spent on `from_state` before transitioning
- `device` — Platform category
- `event_timestamp` — Chronological event timestamp

### Numbered Processing Steps
1. **Build Transition Matrix:** Counts every `from_state → to_state` jump across all `119,287` events and converts counts into row percentages (`P(Next | Current)`).
2. **Track Absorbing Outcomes:** Totals finalized sessions (`6,864` `S7_Activated`, `17,944` `DROP_OFF`; `192` / `0.77%` remaining open/in-progress).
3. **Score Cognitive Friction:** Calculates Shannon hesitation entropy `H(Sᵢ)` in bits, backward-loop %, direct drop-off %, and median dwell time for each active screen `S1`–`S6`.
4. **Rank & Simulate Fix ROI:** Scores every step (`S4` wins at **`56.31`**, more than **2×** #2 `S5` at `25.60`) and simulates the activation lift from fixing `S4_KYC_Doc_Upload` alone.
5. **Export Decision Artifacts (`outputs/`):**
   - `onboarding_sankey_flow.png` & `.html` — Flow map highlighting the `S4 → S2` hesitation loop.
   - `transition_entropy_heatmap.png` & `.html` — Transition probability heatmap + ranked entropy bars.
   - `markov_transition_matrix.csv` & `step_friction_rankings.csv` — Exact tabular metrics.
   - `summary_metrics.json` & `summary_report.md` — Executive metrics summary.

---

## 7. Visual Results & "How to Read Every Chart" Guide

Interactive Plotly versions live at [tanveerd1.github.io/onboarding-funnel-cognitive-friction-mapper](https://tanveerd1.github.io/onboarding-funnel-cognitive-friction-mapper/).

### Chart 1: Onboarding Funnel Flow & Backward Hesitation Loops
![Onboarding Funnel Flow Diagram Highlighting S4 to S2 Backward Hesitation Loop](outputs/onboarding_sankey_flow.png)

- **X-Axis & Y-Axis (In Plain Words):**
  - Left-to-right shows the **intended onboarding journey** (`S1 Landing` → `S6 First Action` → green **`S7 Activated`**).
  - Arcs **above** the boxes show **backward confusion loops** (users retreating to earlier steps).
  - Arrows **below** the boxes show **direct drop-offs** into the red `Absorbing DROP_OFF State` bar (`17,944` abandoned sessions).
- **What to Look For:**
  - **Thick solid orange curve above the middle:** **`MAJOR HESITATION LOOP: S4 → S2`** — **`5,302` backward transitions (`24.2%` of all `S4` exits!)**. Compare that against tiny dashed gold arcs elsewhere (`S2→S1: 1,387`, `S3→S2: 991`, `S4→S3: 1,706`, `S5→S4: 678`, `S6→S5: 237`).
  - **Thick crimson downward arrow under `S4`:** **`−5,327` direct abandonments (`24.3%` drop-off)**—the single biggest leak in the entire product.
  - **Light-blue forward bars:** Healthy screens forward `78%`–`85%` of traffic (and **`90%`** from `S6 → S7`), whereas **`S4 → S5` drops to just `44%`**.
- **Business Decision Rule:** **Freeze redesigns on `S1`, `S2`, `S3`, and `S6`** and dedicate the next sprint to **`S4_KYC_Doc_Upload`** (add inline document checklists, auto-crop preview, and editable account details without losing progress).

### Chart 2: Markov Transition Probability Matrix & Shannon Hesitation Entropy
![Markov Chain Transition Matrix and Step-Level Hesitation Entropy](outputs/transition_entropy_heatmap.png)

- **X-Axis & Y-Axis (In Plain Words):**
  - *Left panel (Heatmap):* **Y-axis** = `Current State` (where the user is now). **X-axis** = `Next State` (where they go next). Color runs from **pale yellow (`0.0` = never)** to **deep navy (`1.0` = everyone)**.
  - *Right panel (Bar chart):* **X-axis** = `Shannon Entropy (bits)`—higher means more scattered, uncertain paths. **Y-axis** = onboarding steps sorted from *most confusing* (top) to *clearest* (bottom).
- **What to Look For:**
  - *Left panel:* Every healthy screen has **one solid dark-navy square** marching down the diagonal (`0.84`, `0.82`, `0.85`, `0.78`, `0.90`). Look at row **`S4 KYC Doc Upload`**—the dark square **vanishes** and splits into **3 pale/teal smudges**: `0.24` backward to `S2`, `0.44` forward to `S5`, and `0.24` to `DROP OFF` (plus `0.08` to `S3`).
  - *Right panel:* **`S4 KYC Doc Upload` stands out in bold orange at `1.80 bits (loop 32.0%)`**—nearly **2× higher** than runner-up `S5 Bank Link` (`0.95 bits`, `loop 6.9%`) and **over 3× higher** than `S6 First Action` (`0.55 bits`, `loop 3.1%`).
- **Business Decision Rule:** Aim for **one dark-navy forward cell (`≥ 0.75`)** on every row and **entropy below `1.0 bit`**. Any orange bar above `1.0 bit` signals a broken flow requiring immediate UX triage.

---

## 8. Benchmark Results & Concrete ROI Impact

All numbers below come directly from [`outputs/summary_metrics.json`](outputs/summary_metrics.json) (deterministic synthetic benchmark, `seed=42`).

### Funnel-Wide Summary
- **Total Sessions:** `25,000` (`119,287` clickstream events)
- **Baseline Activation:** **`6,864` (`27.46%`)** · **Total Drop-Offs:** **`17,944` (`71.78%`)** · **Unfinished/Open:** `192` (`0.77%`)
- **Simulated Fix ROI (`S4_KYC_Doc_Upload`):** **`+1,678` incremental activations (`+6.71 pp` lift, pushing activation from `27.46% → 34.17%`)** without touching any other screen.

### Step-Level Friction Priority Rankings

| Rank | Step | Total Visits | Direct Drop-Offs | Drop-Off Rate | Backward Loop | Entropy (bits) | Median Dwell | Friction Score |
| :---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **#1** | **`S4_KYC_Doc_Upload`** | 21,903 | **5,327** | **24.32%** | **32.00%** | **1.8002** | **164.3s** | **56.31** |
| #2 | `S5_Bank_Link` | 9,774 | 1,450 | 14.84% | 6.94% | 0.9526 | 56.5s | 25.60 |
| #3 | `S2_Account_Info` | 28,541 | 3,746 | 13.12% | 4.86% | 0.8311 | 50.7s | 22.10 |
| #4 | `S3_Email_Verify` | 25,078 | 2,800 | 11.17% | 3.95% | 0.7381 | 29.6s | 18.54 |
| #5 | `S1_Landing` | 26,386 | 4,117 | 15.60% | 0.00% | 0.6247 | 19.2s | 15.90 |
| #6 | `S6_First_Action` | 7,605 | 504 | 6.63% | 3.12% | 0.5489 | 42.6s | 14.56 |

---

## 9. Data Provenance, Honest Limitations & 3-Command Quickstart

- **Data Provenance:** All reported metrics, Sankey flows, transition matrices, and ROI projections are generated from a deterministic synthetic clickstream dataset (`data/generate_synthetic_data.py`, `seed=42`; `25,000` simulated onboarding sessions across 7 steps)—**not** proprietary fintech or product-analytics logs.
- **Honest Statistical Assumptions & Limitations:**
  - *First-Order Markov (Memoryless) Assumption:* Transition probabilities depend only on the *current* screen, ignoring how many times a user has already visited it (a user returning to `S2` for a third time behaves differently than a first-time visitor).
  - *Session Timeout & Asynchronous KYC Bias:* Users who pause to photograph an ID and return in a fresh session may be misclassified as `DROP_OFF` unless cross-session identity stitching is enabled.
  - *Aggregate Matrix Assumption:* Blending all traffic together hides differences across iOS vs. Android, organic vs. paid channels, and regions. Always segment matrices before finalizing product roadmaps.
- **Before Production Deployment:** Audit tracking completeness and duplicate events on live telemetry, stitch asynchronous KYC sessions by user ID, run segmented matrices by device/channel, and pair high-entropy flags with 5–10 real session replays or usability interviews before shipping a redesign.

### 3-Command Quickstart (CPU-Only Python)
```powershell
pip install -r requirements.txt
python data/generate_synthetic_data.py
python src/pipeline.py
```
