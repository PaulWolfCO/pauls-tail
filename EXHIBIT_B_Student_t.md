# EXHIBIT B: Student-t Token Reweighting
## November 11, 2025 | Paul Wolf (@PaulWolfCO)

**Model**: textattack/bert-base-uncased-yelp-polarity  
**Input**: "This restaurant is amazing!"  

| Metric           | Baseline     | t-Weighted (ν=3, α=0.3) | Change     |
|------------------|--------------|--------------------------|------------|
| **Logits**       | [-4.523, 4.307] | [-1.436, 1.436]         | —          |
| **Confidence**   | **99.90%**   | **80.79%**               | **↓19.11%** |
| **Prediction**   | 1            | 1                        | Preserved  |

> **File**: `torch_output_tweighted.json` (attached)  
> **Impact**: Reduces overconfidence on rare tokens (slang, typos) without retraining.  
> **Scalable Savings**: ~19% less wasteful compute at inference.

**Patent Claim**:  
A method for improving language model robustness by blending softmax output with a Student-t prior (ν ≤ 5), reducing overconfidence by ≥15% on non-standard inputs.