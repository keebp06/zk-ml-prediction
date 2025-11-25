# Zero-Knowledge Proof (ZKP) for Verifiable AI Model Predictions

This project is a **Codespaces-ready** prototype that matches your proposal:
> *Zero-Knowledge Proof (ZKP) System for Verifiable AI Model Predictions*.

It demonstrates how a tiny **decision tree model** can:
- Make a prediction on a private input, and
- Generate a **zk-SNARK proof** that the prediction was computed correctly,
- **Without revealing** the model parameters or the input features.

---

## 🚀 1. Open in GitHub Codespaces

1. Create a new GitHub repo (e.g., `zk-ml-prediction`).
2. Upload all the files from this folder into the repo.
3. Click the green **"Code" → "Create codespace on main"** button on GitHub.

You will now have:
- A full Linux dev environment
- With Node.js and Python available
- Perfect for Circom + snarkjs + Python.

---

## 📦 2. Install Dependencies (inside Codespaces terminal)

### 2.1 Install Python packages

```bash
pip install -r requirements.txt
```

### 2.2 Install Circom & snarkjs globally

```bash
npm install -g circom
npm install -g snarkjs
npm install circomlib
```

> `circomlib` gives us the `LessThan` comparator used in the circuit.

---

## 🧠 3. Train the Decision Tree Model (Python Part)

Run:

```bash
python train_model.py
```

This will:
- Train a tiny decision stump (depth=1) on the Iris dataset
- Save the model to `decision_tree.pkl`
- Print the learned threshold and leaf labels

You should see output like:

```text
Model trained and saved to decision_tree.pkl
Threshold (unscaled): 5.550000...
Left leaf label: 0
Right leaf label: 1
```

---

## 🧾 4. Generate Private Inputs for the ZK Circuit

Now run:

```bash
python generate_input.py
```

This will:

- Load `decision_tree.pkl`
- Take one sample from the Iris dataset
- **Scale** the feature and threshold by 1000 (to turn floats into integers)
- Write a file called `sample_input.json`

Example generated JSON:

```json
{
  "f0": 5140,
  "t0": 5450,
  "l_label": 0,
  "r_label": 1
}
```

All of these are **private inputs** to the circuit.

---

## 🧮 5. Compile the Circom Circuit

The circuit is in `decision_stump.circom`.

Compile it:

```bash
circom decision_stump.circom --r1cs --wasm --sym
```

This generates:
- `decision_stump.r1cs`  – constraint system
- `decision_stump_js/decision_stump.wasm` – witness generator
- `decision_stump.sym` – symbols (for debugging)

---

## 📡 6. Powers of Tau (Phase 1)

Create a small Powers of Tau ceremony (local, for demo):

```bash
snarkjs powersoftau new bn128 12 pot12_0000.ptau
snarkjs powersoftau contribute pot12_0000.ptau pot12_0001.ptau -e="any random text"
snarkjs powersoftau prepare phase2 pot12_0001.ptau pot12_final.ptau
```

This will output `pot12_final.ptau` needed for Groth16 setup.

---

## 🔐 7. Groth16 Setup (Phase 2)

Run:

```bash
snarkjs groth16 setup decision_stump.r1cs pot12_final.ptau stump_0000.zkey
snarkjs zkey contribute stump_0000.zkey stump_final.zkey -e="another random text"
snarkjs zkey export verificationkey stump_final.zkey verification_key.json
```

Now you have:
- `stump_final.zkey` – proving key
- `verification_key.json` – public verification key

---

## 📁 8. Generate a Witness

Use the WASM and the generated private input file:

```bash
node decision_stump_js/generate_witness.js decision_stump_js/decision_stump.wasm sample_input.json witness.wtns
```

This computes the full witness (all wire values) for the circuit.

---

## 📜 9. Generate a zk-SNARK Proof

```bash
snarkjs groth16 prove stump_final.zkey witness.wtns proof.json public.json
```

This outputs:

- `proof.json` – the zk-SNARK proof
- `public.json` – public outputs (here: only the predicted label)

Open `public.json` to see the model's prediction.

---

## ✅ 10. Verify the Proof

Finally, verify:

```bash
snarkjs groth16 verify verification_key.json public.json proof.json
```

If everything is correct, you will see:

```text
OK
```

This means:

> “The prediction inside `public.json` **must** have come from some (secret) input feature and (secret) model parameters that satisfy the decision stump circuit. The verifier is convinced **without learning** the feature or the parameters.”

---

## 🧩 How This Matches Your Proposal

- **AI model**: a simple decision stump trained on Iris dataset (`train_model.py`).
- **ZKP system**: Circom circuit + Groth16 (`decision_stump.circom`, `snarkjs` steps).
- **Privacy**:
  - Input feature `f0` is private.
  - Threshold `t0` and leaf labels (`l_label`, `r_label`) are private.
  - Only the final **prediction** is public.
- **Verifier**:
  - Uses `verification_key.json`, `proof.json`, and `public.json`.
  - Confirms the computation was performed honestly without seeing data.

You can now:
- Show **code demos** in Codespaces,
- Explain each step in your report/presentation,
- Extend to slightly more complex models later (more features, deeper trees).

---

## 📂 Project Structure

```text
zk-ml-prediction/
├── README.md
├── requirements.txt
├── package.json
├── train_model.py
├── generate_input.py
├── decision_stump.circom
└── (generated files after running commands)
```

---

## 🧠 Next Possible Extensions

- Replace stump with a small depth-2 tree.
- Encode more features with scaling (fixed-point).
- Compare zk-SNARK (Groth16) vs zk-STARK (different library) in terms of:
  - Proof size
  - Proving time
  - Verification time

For your current course project, this repo already gives you a **complete, working proof-of-concept** that’s faithful to your PDF proposal.
