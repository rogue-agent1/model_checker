#!/usr/bin/env python3
"""CTL Model Checker — model checking for finite state Kripke structures."""

class KripkeStructure:
    def __init__(self):
        self.states = set(); self.transitions = {}; self.labels = {}
    def add_state(self, s, props=None):
        self.states.add(s); self.labels[s] = set(props or [])
        self.transitions.setdefault(s, set())
    def add_transition(self, s1, s2):
        self.transitions.setdefault(s1, set()).add(s2)
    def pre(self, states):
        return {s for s in self.states if self.transitions[s] & states}

class CTL:
    @staticmethod
    def atom(ks, prop): return {s for s in ks.states if prop in ks.labels[s]}
    @staticmethod
    def EX(ks, states): return ks.pre(states)
    @staticmethod
    def AX(ks, states): return ks.states - ks.pre(ks.states - states)
    @staticmethod
    def EF(ks, states):
        result = set(states)
        while True:
            new = result | ks.pre(result)
            if new == result: return result
            result = new
    @staticmethod
    def AF(ks, states):
        result = set(states)
        while True:
            new = result | {s for s in ks.states if ks.transitions[s] and ks.transitions[s] <= result}
            if new == result: return result
            result = new
    @staticmethod
    def AG(ks, states): return ks.states - CTL.EF(ks, ks.states - states)

if __name__ == "__main__":
    ks = KripkeStructure()
    ks.add_state("s0", ["start"]); ks.add_state("s1", ["heat"])
    ks.add_state("s2", ["heat", "ready"]); ks.add_state("s3", ["error"])
    ks.add_transition("s0","s1"); ks.add_transition("s1","s2")
    ks.add_transition("s2","s0"); ks.add_transition("s1","s3"); ks.add_transition("s3","s0")
    heat = CTL.atom(ks, "heat"); ready = CTL.atom(ks, "ready")
    print(f"EF(ready): {CTL.EF(ks, ready)}")
    print(f"AG(EF(ready)): {CTL.AG(ks, CTL.EF(ks, ready))}")
    print(f"AF(heat): {CTL.AF(ks, heat)}")
