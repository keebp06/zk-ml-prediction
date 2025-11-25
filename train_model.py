
import joblib
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
import numpy as np

# Train a tiny decision stump (depth=1) on Iris dataset

def main():
    data = load_iris()
    X = data.data  # shape (150, 4)
    y = data.target  # 0,1,2

    # We only use the first feature (sepal length) for a 1D stump
    X_feature = X[:, [0]]

    clf = DecisionTreeClassifier(max_depth=1, random_state=0)
    clf.fit(X_feature, y)

    joblib.dump(clf, "decision_tree.pkl")

    tree = clf.tree_

    # Root node is index 0
    threshold = tree.threshold[0]
    left_child = tree.children_left[0]
    right_child = tree.children_right[0]

    left_label = int(np.argmax(tree.value[left_child][0]))
    right_label = int(np.argmax(tree.value[right_child][0]))

    print("Model trained and saved to decision_tree.pkl")
    print(f"Threshold (unscaled) at root on feature 0: {threshold}")
    print(f"Left leaf label: {left_label}")
    print(f"Right leaf label: {right_label}")

    # Small note to user
    print("\\nYou will next run `python generate_input.py` to create sample_input.json")
    print("which will scale the feature & threshold and prepare private inputs for the ZK circuit.")

if __name__ == "__main__":
    main()
