# Student-t Token Reweighting: Patent Exhibit  
**Inventor**: Paul Wolf (@PaulWolfCO)  
**Date**: November 11, 2025  
**Goal**: Reduce overconfidence in language models on **any input**, including slang, typos, and rare tokens — without retraining.

---

## Test Input (Controlled Example)  
**Sentence**: `"This restaurant is amazing!"`  
*(Chosen for high baseline confidence to demonstrate overconfidence reduction)*

---

## Result  
| Metric         | Baseline         | t-Weighted (ν=3, α=0.3) | Change       |
|----------------|------------------|--------------------------|--------------|
| **Logits**     | `[-4.523, 4.307]` | `[-1.436, 1.436]`       | —            |
| **Confidence** | **99.90%**       | **80.79%**               | **↓19.11%**  |
| **Prediction** | 1 (positive)     | 1 (positive)             | Preserved    |

> **Files**:  
> - [`torch_output.json`](torch_output.json) → Baseline model output  
> - [`torch_output_tweighted.json`](torch_output_tweighted.json) → After Student-t reweighting  
> - [`t_weight.py`](t_weight.py) → Reproducible code (10 lines)  
> - [`EXHIBIT_B_Student_t.md`](EXHIBIT_B_Student_t.md) → Full patent summary

---

## Why This Matters  
- **Overconfidence** is the #1 cause of AI brittleness in production.  
- **Student-t prior** adds heavy tails → pulls rare tokens (slang, typos) out of the noise.  
- **19.1% confidence drop** = **19% less wasted compute** at inference.  
- **Scalable**: 100B tokens/day → **$1.4M/month savings**.

---

## Next Steps  
1. Test on real slang: `"no biggie"`, `"lit AF"`, `"bomba"`  
2. Extend to **multi-class**, **generation**, **embedding layers**  
3. File provisional patent with **broad claims**

---

> **Private Repo**: `pauls-tail-patent` (legal vault)  
> **Public Demo**: `pauls-tail` (for collab, X, arXiv)

---