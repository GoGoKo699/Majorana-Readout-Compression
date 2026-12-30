# Reproduce the finite checks

From the project root, with Python 3.10 or newer using only the standard library, run

```sh
python3 verify.py
```

The checks compare signed intersection sums with direct subset enumeration and test both parity endpoints. Direct subset enumeration runs through five modes. The damping bound and the elementary retained-mode guarantee are tested through 25 modes. Finite checks use tolerance 10⁻¹³ where exponentials enter.

The last line begins with `PASS`. Run without the Python optimization flag so assertions remain active. The [analytic proof](../science/result.md) supplies the general claim.

[Source](../verify.py) · [Overview](../README.md)
