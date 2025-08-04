# 🧩 Polynomial and Experimental 3-SAT Solver by Tuple Intersection

This is a **modest, exploratory 3-SAT solver** based on a polynomial-time intersection mechanism using JSON-like partial truth assignments.  
It processes clauses as OR nodes and intersects their valid assignments to determine satisfiability (SAT or UNSAT).

> ⚠️ This is an experimental approach, not an established algorithm.  
> 🛠️ All ideas, suggestions, and improvements are welcome — especially around optimization or how to better represent and process sets.

---

## ⏱️ About Complexity

While this approach is experimental and promising in practice, it’s important to clarify:

- Each clause is handled independently and generates up to 8 partial assignments (for 3 variables).
- The process intersects these sets progressively.
- In the **worst case**, if no reduction happens during intersection, the combined assignment space can grow exponentially.

> ⚠️ Thus, while this method can behave **polynomially in many practical cases**, especially when contradictions reduce the space early,  
> **it is not guaranteed to be polynomial in the theoretical worst case**.

Still, this makes it an interesting method for exploring satisfiability **efficiently in many real-world scenarios**.

---

## 📁 Project Structure

```
3-SAT/
├── intersection_3-sat.py       # Full solver with test runner
├── simple_3-sat.py             # Minimal educational version
└── tests/
    ├── test1.json              # Basic test (SAT)
    ├── test2.json              # Moderate test (SAT)
    ├── test3.json              # Minimal test (UNSAT)
    ├── test4.json              # Large unsat test
    └── test5.json              # Large sat test
```

---

## 🚀 How It Works

Each clause (node) is defined as 3 literals with target boolean values, e.g.:

```json
{ "keys": ["a", "b", "c"], "values": [1, 0, 1] }
```

This means the clause is satisfied if:

- `a == 1` **OR**
- `b == 0` **OR**
- `c == 1`

The solver:

1. Generates all 2³ valid assignments for each clause.
2. Intersects the results of each clause progressively.
3. If intersection is empty ⇒ **UNSAT**.
4. Otherwise ⇒ **SAT**, with at least one satisfying assignment.

---

## 🧪 Tests

Put your clause JSON files in the `tests/` folder and run:

```bash
python intersection_3-sat.py
```

### Output example

```
=== Running test: test2.json ===
SAT — 1 satisfying assignments found.
Displaying all satisfying assignments:
{'a': 1, 'b': 0, 'c': 1, 'x': 1, 'y': 0}
```

---

## 🎓 For Learning

Check out `simple_3-sat.py` for a minimal and clear implementation that shows the core idea in action.  
It’s a great entry point to understanding how tuple sets and clause intersections work.

---

## ⚙️ Configuration

Inside `intersection_3-sat.py` you can configure:

```python
LIMIT_SOLUTIONS = 100  # Controls max number of satisfying assignments returned
```

---

## 🧠 Motivation

This is an attempt to explore whether a **set-based, intersection-driven strategy** can offer useful insights for solving 3-SAT efficiently in practical cases.  
It makes no claims of completeness or formal guarantees — just a practical tool and a space to experiment.

---

## 🤝 Contributions Welcome

Whether you're into SAT theory, Python optimization, or just curious about alternate formulations — your ideas are welcome.  
Feel free to fork, experiment, and share back improvements.

---

## 🛠 Author

**Rafael Andrés Céspedes Basteiro**  
Computer Science Engineer

---

---

## ✨ Idea and Acknowledgment

This solver is based on an original idea by **Rafael Andrés Céspedes Basteiro**:  
intersecting partial truth assignments as a strategy to evaluate 3-SAT problems efficiently.

> 🙏 If this method inspires research, software, or academic work, I kindly ask for acknowledgment of the original idea.  
> A reference, mention, or citation is deeply appreciated.

## 📜 License

MIT License
