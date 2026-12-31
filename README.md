# SWYNEX VLSI Internship, Task 1: Specify Logic

Simulated digital controller (fictional practice case, synthetic data).

## Signals
| Signal | Dataset field | Direction | Meaning |
|---|---|---|---|
| clk | (not in dataset, assumed) | input | System clock |
| R | reset | input | Reset, active high |
| E | enable | input | Enable, active high |
| A | input_a | input | Data input A |
| B | input_b | input | Data input B |
| Y | expected_output | output | Controller output |

## Logic equation
    Y_next = (NOT R) AND E AND A AND B

## Clock and reset assumptions (my design decisions)
1. Single clock domain; Y is registered and updates on the rising edge of clk.
2. Clock period is 10 ns (100 MHz), chosen only for later simulation.
3. Reset is synchronous and active high: R=1 at a rising edge makes Y=0.
4. Reset has priority over enable.
5. E=0 gives Y=0. The output does not hold its previous value.
6. Inputs are stable around the rising edge (setup and hold are met).
7. Y is unknown before the first rising edge, so apply reset at start-up.

The data supports active-high reset (every R=1 row gives 0). The data does not contain
timing, so the clock, synchronous reset and registered output are assumptions.

## Truth table (values of Y after the rising clock edge)
| Case | R | E | A | B | Y |
|---|---|---|---|---|---|
| T01 | 0 | 0 | 0 | 0 | 0 |
| T02 | 0 | 0 | 0 | 1 | 0 |
| T03 | 0 | 0 | 1 | 0 | 0 |
| T04 | 0 | 0 | 1 | 1 | 0 |
| T05 | 0 | 1 | 0 | 0 | 0 |
| T06 | 0 | 1 | 0 | 1 | 0 |
| T07 | 0 | 1 | 1 | 0 | 0 |
| T08 | 0 | 1 | 1 | 1 | 1 |
| T09 | 1 | 0 | 0 | 0 | 0 |
| T10 | 1 | 0 | 0 | 1 | 0 |
| T11 | 1 | 0 | 1 | 0 | 0 |
| T12 | 1 | 0 | 1 | 1 | 0 |
| T13 | 1 | 1 | 0 | 0 | 0 |
| T14 | 1 | 1 | 0 | 1 | 0 |
| T15 | 1 | 1 | 1 | 0 | 0 |
| T16 | 1 | 1 | 1 | 1 | 0 |

## Workflow: original input to output
1. Kept the supplied files unchanged in `input/`.
2. Read the 16 rows and derived the equation: Y is 1 only in case T08.
3. Recorded the clock and reset assumptions above.
4. Ran `validate.py`, which writes the three files in `output/`.

## Setup
Python 3, standard library only. Run: `python validate.py`

## Validation
| ID | Case | Expected | Observed | Result |
|---|---|---|---|---|
| T01 | Normal input: R=0 E=1 A=1 B=1 | 1 | 1 | PASS |
| T02 | Missing input: input_b empty (synthetic) | REJECTED: missing value for input_b | REJECTED: missing value for input_b | PASS |
| T03 | Constraint violation: input_a=2 (synthetic) | REJECTED: input_a=2 is not 0 or 1 | REJECTED: input_a=2 is not 0 or 1 | PASS |

All 16 truth table rows match the model (see `output/test_log.txt`).
Test IDs T01 to T03 here follow the validation template and are separate from dataset case IDs.

## Limitations
- The check is a Python model of the equation. It does not verify clock edges, reset timing or hardware.
- No Verilog, simulation or synthesis is included (Verilog and testbench are later tasks).
- Unknown (X) and high-impedance (Z) signal values are not covered.
- Missing values are rejected, never filled in.
