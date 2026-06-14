# Contributing to NetPredict-RTL

Thank you for your interest in contributing to NetPredict-RTL! 

## How to Contribute

### Reporting Bugs
If you find a bug, please create an issue containing:
- The graph size or netlist that caused the issue.
- Expected timing vs Predicted timing.
- Your Python environment (`pip freeze`).

### Pull Requests
1. Fork the repo and create your branch from `main`.
2. If you've added code that should be tested, add tests in the `tests/` directory.
3. Ensure the test suite passes (`pytest`).
4. Format your code with `black`.
5. Issue a pull request with a comprehensive description of changes.

### Adding New Features
We are actively looking for contributions regarding:
- Support for GNNs (Graph Neural Networks) using PyTorch Geometric.
- Integration with real Vivado Tcl scripts for delay extraction.
- Support for ASIC-based delay estimation models.
