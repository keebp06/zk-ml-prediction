
import json
import joblib
from sklearn.datasets import load_iris
import numpy as np

SCALE = 1000  # scale floats -> integers for the ZK circuit

def main():
    # Load the trained model
    clf = joblib.load("decision_tree.pkl")

    # Load dataset and pick a single sample
    data = load_iris()
    X = data.data
    y = data.target

    idx = 0  # choose sample index (can change if you like)
    sample = X[idx]
    true_label = int(y[idx])

    # Tree parameters
    tree = clf.tree_
    threshold = float(tree.threshold[0])
    left_child = tree.children_left[0]
    right_child = tree.children_right[0]

    left_label = int(np.argmax(tree.value[left_child][0]))
    right_label = int(np.argmax(tree.value[right_child][0]))

    f0_unscaled = float(sample[0])
    f0_scaled = int(round(f0_unscaled * SCALE))
    t0_scaled = int(round(threshold * SCALE))

    input_data = {
        "f0": f0_scaled,
        "t0": t0_scaled,
        "l_label": left_label,
        "r_label": right_label
    }

    with open("sample_input.json", "w") as f:
        json.dump(input_data, f, indent=2)

    print("Generated sample_input.json for the ZK circuit.")
    print(f"Chosen sample index: {idx}")
    print(f"Original feature f0 (sepal length): {f0_unscaled}")
    print(f"True dataset label (for your info only, not used by the circuit): {true_label}")
    print(f"Scaled f0 (for circuit): {f0_scaled}")
    print(f"Scaled threshold t0 (for circuit): {t0_scaled}")
    print(f"Left leaf label: {left_label}")
    print(f"Right leaf label: {right_label}")
    print("\\nYou can now run the Circom + snarkjs steps described in README.md")

if __name__ == "__main__":
    main()
