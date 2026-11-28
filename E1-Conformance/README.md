# E1 Architecture Conformance Test

Checks that Session Service never references vendor-specific code. The `src`
folder is a minimal skeleton of the B2 modules for the test to inspect.
Requires Python 3.9 or later and no third-party packages.

Run from this `E1-Conformance` directory:

```sh
python3 -m unittest discover -s tests -v
```
