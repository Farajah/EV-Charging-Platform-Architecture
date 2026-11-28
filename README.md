# EV Charging Platform Architecture (CS560 Assignment 2)

Author: Ebenezar Farajah Omwenga

- [`report/`](report/) – assignment submission PDF
- [`Final submission PDF`](report/SE_Submission_Ass_No_2.pdf)
- `diagrams/` – draw.io source files and exported PNG images, by task
- `C4-Implementation/` – pricing code for Task C4
- `E1-Conformance/` – architecture conformance test for Task E1
- `.github/workflows/conformance.yml` – runs the E1 test in CI

Run the pricing demo:

```sh
cd C4-Implementation
python3 src/main.py
```

Run the architecture test:

```sh
cd E1-Conformance
python3 -m unittest discover -s tests -v
```
