# t_weight.py
import json
import torch
from scipy.stats import t

# -------------------------------------------------
# 1. Load baseline
# -------------------------------------------------
with open("torch_output.json", "r") as f:
    data = json.load(f)

logits = torch.tensor(data["logits"])
print(f"Original logits: {logits.tolist()}")
print(f"Original prediction: {data['prediction']}")

# -------------------------------------------------
# 2. Student-t reweighting (ν = 3)
# -------------------------------------------------
df = 3
probs = torch.softmax(logits, dim=-1)

# t-pdf for class 0 and 1
t_pdf = t.pdf([0, 1], df)
t_weights = torch.tensor(t_pdf)
t_weights = t_weights / t_weights.sum()

# -------------------------------------------------
# 3. Blend: 70% model + 30% t-prior
# -------------------------------------------------
alpha = 0.3
adjusted_probs = (1 - alpha) * probs + alpha * t_weights
adjusted_logits = torch.log(adjusted_probs / (1 - adjusted_probs))

new_pred = int(adjusted_logits.argmax().item())
print(f"t-weighted logits: {adjusted_logits.tolist()[0]}")
print(f"New prediction: {new_pred}")

# -------------------------------------------------
# 4. Save full result
# -------------------------------------------------
result = {
    "original": data,
    "t_df": df,
    "blend_alpha": alpha,
    "t_weights": t_weights.tolist(),
    "adjusted_logits": adjusted_logits.tolist()[0],
    "new_prediction": new_pred
}

with open("torch_output_tweighted.json", "w") as f:
    json.dump(result, f, indent=2)

print("SAVED: torch_output_tweighted.json")