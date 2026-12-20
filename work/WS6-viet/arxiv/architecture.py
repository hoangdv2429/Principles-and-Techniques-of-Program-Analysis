"""Reflow the runner SVG for one IEEE column and export the report original."""
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[2] / "Code/architecture.svg"
VI = HERE.parent / "bao_cao/figures/architecture-vi.pdf"
LABELS = {
    "inputs": "src/ + features + steps + mutants.json",
    "snapshot": "Freeze inputs and verify hashes",
    "core": "CLI core: static checks and sampling",
    "adapter": "Behave: separate discovery and execution",
    "base": "Run on the original program",
    "verdict": "Baseline passed?",
    "mutation": "Patch and rerun each mutant",
    "blocked": "Skip mutants",
    "classify": "Killed / survived / unknown",
    "receipt": "Execution record: hashes, sample and policy",
    "aggregate": "CLI core: aggregate G4 outcomes",
    "output": "review.md + summary.json + logs",
}
EDGES = {"core->receipt": 'style=dashed, constraint=false, label="Offline"',
         "verdict->mutation": 'label="Yes"', "verdict->blocked": 'label="No"'}


def main():
    groups = ET.parse(SOURCE).findall(".//{*}g")
    nodes = {g.findtext("{*}title") for g in groups if g.get("class") == "node"}
    if nodes != LABELS.keys():
        raise ValueError("Update the English labels for the current runner diagram")
    dot = ['digraph runner {', 'graph [margin=0, ranksep=.13, nodesep=.16, pad=.04]',
           'node [shape=box, style="rounded,filled", color="#47647b", fillcolor="#edf4fa",'
           ' fontname="DejaVu Sans", fontsize=11, height=.26, margin=".08,.045"]',
           'edge [color="#47647b", arrowsize=.6, fontsize=10, fontname="DejaVu Sans"]']
    for name, label in LABELS.items():
        dot.append(f'{name} [label="{label}"]')
    dot.extend(['verdict [shape=diamond, style=filled, fillcolor="#fff2d6"]',
                'blocked [fillcolor="#fce5df"]', 'output [fillcolor="#def2e8"]'])
    for group in groups:
        if group.get("class") == "edge":
            edge = group.findtext("{*}title")
            dot.append(f'{edge} [{EDGES.get(edge, "")}]')
    dot.append("}")
    subprocess.run(["dot", "-Tpdf", "-o", HERE / "architecture.pdf"],
                   input="\n".join(dot), text=True, check=True)
    VI.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["inkscape", SOURCE, f"--export-filename={VI}"], check=True)


if __name__ == "__main__":
    main()
