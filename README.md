# Saving qubits before a Majorana measurement

**How much of a fermionic state must stay coherent until a many-body observable is named?**

For an even degree k between two and n on n modes, retaining a fixed nonzero fraction of every observable’s contrast lets the device save order n/k qubits. Measuring total parity saves one qubit exactly. Further savings impose an exponential loss with exponent of order k times the extra discarded fraction when at least half the modes are kept.

At degree near √n a device can discard order √n qubits and still provide a sign with constant visibility. At degree near n the same visibility allows only a bounded number of discarded qubits.

The receiver has one input state and free classical storage. The proof covers collective instruments. The fixed-degree result does not optimize the sample cost of many-copy tomography.

## [Saving modes or measuring across a cut](science/crossing-visibility.md)

With g early crossing gates and q modes retained per lab, the best uniform visibility for a later crossing question has order min{1, (√g + q)/n}. The [joint analysis](science/crossing-visibility.md) connects this model with [Fermionic-Correlation-Readout](https://github.com/GoGoKo699/Fermionic-Correlation-Readout).

## Read and check

Start with [the physical model and theorem](science/model.md) or go directly to [the proof](science/result.md). The [source comparison](references/README.md) identifies the inherited tools. For a guided route, use [the learning bridge](learning/BRIDGE.md) and [30 milestones](learning/MILESTONES.md).

Run `python3 verify.py` from this directory. The checks compare signed intersection sums with direct subset enumeration and test both parity endpoints. See [requirements and expected output](verification/README.md).

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
