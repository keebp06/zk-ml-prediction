pragma circom 2.1.7;

// Simple decision stump circuit:
// If f0 < t0 then prediction = l_label else prediction = r_label.
// All inputs (f0, t0, l_label, r_label) are PRIVATE.
// Only the output `prediction` is PUBLIC.
//
// We use LessThan from circomlib as a comparator on integer values.
// Make sure you have installed circomlib via `npm install circomlib`
// and that this include path is correct for your setup.

include "node_modules/circomlib/circuits/comparators.circom";

template DecisionStump() {
    // PRIVATE inputs: scaled feature & threshold, and labels
    signal input f0;       // scaled feature value (e.g., sepal length * 1000)
    signal input t0;       // scaled threshold from the trained tree
    signal input l_label;  // label if f0 < t0
    signal input r_label;  // label if f0 >= t0

    // PUBLIC output: predicted class label
    signal output prediction;

    // Comparator: is f0 < t0 ?
    // We assume values fit into 16 bits after scaling.
    component cmp = LessThan(16);
    cmp.in[0] <== f0;
    cmp.in[1] <== t0;

    signal isLeft;
    isLeft <== cmp.out;   // 1 if f0 < t0, else 0

    // prediction = isLeft * l_label + (1 - isLeft) * r_label
    signal one;
    one <== 1;

    signal notLeft;
    notLeft <== one - isLeft;

    prediction <== isLeft * l_label + notLeft * r_label;
}

component main = DecisionStump();
