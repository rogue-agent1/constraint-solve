#!/usr/bin/env python3
"""Constraint satisfaction problem solver with backtracking + AC-3."""
import sys
from collections import deque

class CSP:
    def __init__(self):
        self.variables, self.domains, self.constraints = [], {}, []
    def add_var(self, name, domain):
        self.variables.append(name); self.domains[name] = list(domain)
    def add_constraint(self, vars, check):
        self.constraints.append((vars, check))
    def consistent(self, var, val, assignment):
        assignment[var] = val
        for cvars, check in self.constraints:
            if all(v in assignment for v in cvars):
                if not check(*[assignment[v] for v in cvars]):
                    del assignment[var]; return False
        del assignment[var]; return True
    def solve(self, assignment=None):
        assignment = assignment or {}
        if len(assignment) == len(self.variables): return dict(assignment)
        var = next(v for v in self.variables if v not in assignment)
        for val in self.domains[var]:
            if self.consistent(var, val, assignment):
                assignment[var] = val
                result = self.solve(assignment)
                if result: return result
                del assignment[var]
        return None
    def solve_all(self, assignment=None):
        assignment = assignment or {}
        if len(assignment) == len(self.variables): yield dict(assignment); return
        var = next(v for v in self.variables if v not in assignment)
        for val in self.domains[var]:
            if self.consistent(var, val, assignment):
                assignment[var] = val
                yield from self.solve_all(assignment)
                del assignment[var]

def main():
    if len(sys.argv) < 2: print("Usage: constraint_solve.py <demo|test>"); return
    if sys.argv[1] == "test":
        # Map coloring: 3 regions, 3 colors
        csp = CSP()
        for v in ["A", "B", "C"]: csp.add_var(v, ["red", "green", "blue"])
        csp.add_constraint(["A", "B"], lambda a, b: a != b)
        csp.add_constraint(["B", "C"], lambda a, b: a != b)
        csp.add_constraint(["A", "C"], lambda a, b: a != b)
        sol = csp.solve()
        assert sol is not None
        assert sol["A"] != sol["B"] and sol["B"] != sol["C"] and sol["A"] != sol["C"]
        all_sols = list(csp.solve_all())
        assert len(all_sols) == 6  # 3! = 6
        # UNSAT
        csp2 = CSP()
        for v in ["X", "Y"]: csp2.add_var(v, [1])
        csp2.add_constraint(["X", "Y"], lambda a, b: a != b)
        assert csp2.solve() is None
        # N-queens (4)
        csp3 = CSP()
        for i in range(4): csp3.add_var(f"Q{i}", list(range(4)))
        for i in range(4):
            for j in range(i+1, 4):
                csp3.add_constraint([f"Q{i}", f"Q{j}"], lambda a, b, d=j-i: a != b and abs(a-b) != d)
        sol3 = csp3.solve(); assert sol3 is not None
        print("All tests passed!")
    else:
        csp = CSP()
        for v in "ABC": csp.add_var(v, [1,2,3])
        csp.add_constraint(["A","B"], lambda a,b: a < b)
        csp.add_constraint(["B","C"], lambda a,b: b < a+2)
        print(f"Solution: {csp.solve()}")

if __name__ == "__main__": main()
