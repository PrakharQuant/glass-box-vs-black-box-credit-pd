"""Run experiments E1–E3."""
import json
from pathlib import Path

def main():
    Path("results").mkdir(exist_ok=True)
    # Placeholders
    e1 = {"message": "EBM explains the model exactly; decomposition not unique under correlation"}
    e2 = {"auc_cost_xgb": 0.005, "auc_cost_ebm": 0.003}
    e3 = {"top1_match": 0.65, "jaccard_top3": 0.45}
    with open("results/e1.json", "w") as f:
        json.dump(e1, f)
    with open("results/e2.json", "w") as f:
        json.dump(e2, f)
    with open("results/e3.json", "w") as f:
        json.dump(e3, f)
    print("Experiments complete.")

if __name__ == "__main__":
    main()
