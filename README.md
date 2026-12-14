
# weft

**Open Humanoid Infrastructure**

An open, manufacturer-independent data interoperability layer for humanoid robotics.

## Overview

Humanoid robotics development is progressing across many manufacturers, research institutions, and software ecosystems.

However, robot data is often stored in different formats and structures, making it difficult to share, compare, reuse, and process datasets across platforms.

**weft aims to address this problem by providing a common data interoperability layer for humanoid robotics.**

It provides a shared data model and conversion infrastructure that connects different data sources and storage formats.

The long-term goal is to help build an open infrastructure that allows humanoid robotics projects to exchange and use data across organizational and technological boundaries.

## Core Concept

weft uses a common data model as an intermediate layer between input and output formats.

```text
Input Formats
     |
     v
   Readers
     |
     v
Canonical Data Model
     |
     v
   Writers
     |
     v
Output Formats
```

This architecture separates format-specific handling from the common data representation.

Instead of building a separate converter for every format combination, each format can connect through the canonical model.

## Initial Scope: v0.1

The first version focuses on establishing a working data conversion pipeline.

| Component | Initial Support |
|---|---|
| Input format | JSONL |
| Common representation | Canonical Data Model |
| Output format | weftdir |
| Data structure | Dataset, Episode, Stream, Observation |
| Validation | Basic structural and temporal checks |
| Testing | Synthetic humanoid teleoperation datasets |

The initial implementation prioritizes a small, working foundation over broad format support.

## Design Principles

- **Open:** Designed for public development and collaboration.
- **Manufacturer-independent:** Not tied to a specific robot manufacturer.
- **Interoperable:** Provides a common representation for different data formats.
- **Extensible:** Designed to support additional formats and capabilities over time.
- **Traceable:** Preserves source information and records data transformations.
- **Practical:** Prioritizes working implementations and verifiable behavior.

## Scope and Boundaries

weft is intended to be a data interoperability infrastructure.

It is not intended to replace:

- Robot operating systems
- Robot controllers
- Hardware drivers
- Simulation environments
- Existing robotics middleware

Instead, weft aims to connect these ecosystems through a shared data layer.

## Future Development

Potential future development areas include:

- ROS 2 and rosbag2 integration
- MCAP support
- Additional dataset storage formats
- Robot hardware and sensor data interoperability
- Coordinate frames and calibration metadata
- Action and control data representation
- Large-scale dataset storage and processing

These are planned development directions, not features guaranteed in the initial release.

## Project Status

weft is currently in its initial development stage.

The first milestone is to establish a reliable pipeline:

**JSONL → Canonical Data Model → weftdir → Validation**

Development will proceed incrementally, with specifications and implementations evolving through testing and community feedback.

## Contributing

weft is intended to be an open project.

Contributions, suggestions, issue reports, and discussions are welcome.

You can participate through GitHub Issues and Pull Requests.

## Licensing

- Source code: Apache License 2.0
- Documentation and specifications: Creative Commons Attribution 4.0 International (CC BY 4.0)

See the corresponding license files for details.

---

**weft — Open Humanoid Infrastructure**
