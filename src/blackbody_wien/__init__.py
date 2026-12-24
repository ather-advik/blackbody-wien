from __future__ import annotations

def solve(T,b=2.897771955e-3):
    if T<=0 or b<=0: raise ValueError("temperature and constant must be positive")
    return b/T
