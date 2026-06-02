# VascGraphROM

VascGraphROM is a research codebase for graph-based reduced-order modeling of
cardiovascular flow on one-dimensional vessel centerline graphs. The project
supports pressure and flow-rate rollout experiments on patient-specific vascular
networks and is organized around the TopoGraphROM paper direction: topology-aware
graph transformers for stable reduced-order cardiovascular flow simulation.

Full three-dimensional CFD can provide detailed patient-specific hemodynamics,
but it is too expensive for repeated design, uncertainty, and clinical
exploration. VascGraphROM targets a faster surrogate setting where vascular
geometries are represented as directed centerline graphs, graph nodes carry
hemodynamic and geometric states, and learned models roll pressure and flow rate
forward over time.

## Paper Motivation

The accompanying paper draft, "Topology-Aware Graph Transformers for Stable
Reduced-Order Cardiovascular Flow Simulation", motivates TopoGraphROM as a
hybrid local-global model for centerline blood-flow rollout.

The central idea is that local message passing is well suited to vessel
continuity, but it can require many propagation steps to communicate boundary
conditions, bifurcation effects, stenosis-induced pressure drops, and long-range
wave-propagation information. TopoGraphROM therefore augments vessel graphs with
anatomical node roles, topology-aware positional encodings, and sparse global
attention paths over inlet, outlet, junction, and pathology-relevant anchors.

The intended evaluation setting is patient-held-out prediction of pressure and
flow-rate trajectories, with emphasis on small-data robustness, complex
junctions, stenotic anatomies, and long-horizon rollout stability.

## Current Repository Scope

This repository contains:

- MeshGraphNet-style graph neural network training and rollout code for
  cardiovascular centerline graphs.
- Graph preprocessing and dataset generation utilities for one-dimensional
  vascular networks.
- Boundary-aware supervised loss helpers and lightweight physics-loss scaffolds.
- An experimental `VascularGraphTransformer` model slot that preserves the
  existing training interface while the full topology-aware attention
  implementation is developed.
- Configuration templates for baseline, physics-loss, transformer, and ablation
  experiments.
- Smoke tests with a small bundled graph/model fixture.

## Repository Layout

```text
configs/                 Experiment templates
graph1d/                 Graph generation, normalization, and dataset utilities
network1d/               Training, evaluation, rollout, models, and losses
network1d/models/        MeshGraphNet and experimental transformer model slots
network1d/losses/        Supervised, boundary, and conservation loss helpers
test/                    Smoke tests and compact test fixtures
tools/                   I/O and plotting helpers
```

## Installation

The tested dependency set is pinned because DGL, GraphBolt, Torch, and TorchData
versions need to stay compatible.

```bash
pip install virtualenv
bash create_venv.sh
source gromenv/bin/activate
```

For development in an existing Python environment:

```bash
python -m pip install -e . -r requirements-dev.txt
```

The package currently targets Python `>=3.9,<3.12` and uses:

- `torch==2.2.1`
- `torchdata==0.7.1`
- `dgl==2.1.0`
- `numpy==1.26.4`

## Data Setup

1. Download the graph data used by the original gROM workflow:
   <https://drive.google.com/open?id=1IByz6kyouNtNgnOxKrFK4DnAVu2yh6S1&authuser=lpego%40stanford.edu&usp=drive_fs>
2. Copy `data_location_example.txt` to `data_location.txt`.
3. Edit `data_location.txt` so it points to the folder that contains
   `gromdata/` or the generated graph directory used by your experiment.

Raw `.vtp` geometry files can be inspected with
[ParaView](https://www.paraview.org).

## Generate Graphs

From the repository root:

```bash
python graph1d/generate_graphs.py
```

The graph generation code builds directed centerline graphs with node, edge,
boundary, and vessel-structure features used by downstream training.

## Train

Run the default training entrypoint:

```bash
python network1d/train.py
```

Or pass explicit data and output paths:

```bash
python -m network1d.train \
  --data-location test/test_data/ \
  --graphs-folder graphs/ \
  --epochs 3 \
  --out-dir models/ \
  --seed 10
```

Historical entrypoints remain available as compatibility wrappers:

```bash
python network1d/training.py
python -m network1d.training
```

Trained runs are saved under the selected output directory and include model
weights, serialized parameters, and training/rollout history plots.

## Evaluate

Evaluate a trained model directory:

```bash
python network1d/eval.py models/01.01.1990_00.00.00
```

With explicit data and result paths:

```bash
python -m network1d.eval test/test_data/gnn_model \
  --data-location test/test_data/ \
  --graphs-folder graphs/ \
  --results-dir results/
```

Add `--plot` to generate rollout visualizations in the results directory.

## Configurations

The `configs/` directory captures the main experiment families:

- `mgn_baseline.yaml`: MeshGraphNet baseline.
- `mgn_physics_loss.yaml`: baseline plus physics/loss scaffolding.
- `graph_transformer.yaml`: topology-aware graph-transformer experiment slot.
- `ablation.yaml`: switches for topology and boundary ablations.

These templates document intended experiment settings. The command-line
entrypoints remain the source of truth for currently wired runtime options.

## Tests

Run the smoke tests:

```bash
bash test/run_test_training.sh
bash test/run_test_rollout.sh
```

Or run pytest directly:

```bash
python -m pytest -q
```

## Citation

If you use this repository, cite the project paper when it is available. The
current manuscript direction is:

```text
Topology-Aware Graph Transformers for Stable Reduced-Order Cardiovascular Flow Simulation.
```

This codebase also builds on the graph reduced-order cardiovascular simulation
workflow introduced by Pegolotti et al.:

```text
Pegolotti, L.; Pfaller, M. R.; Rubio, N. L.; Ding, K.; Brugarolas Brufau, R.;
Darve, E.; and Marsden, A. L. 2024. Learning reduced-order models for
cardiovascular simulations with graph neural networks. Computers in Biology and
Medicine, 168: 107676.
```

## License

This project is released under the license in `LICENSE.txt`.
