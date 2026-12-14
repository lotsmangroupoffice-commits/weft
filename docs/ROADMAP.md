# weft Roadmap

**Version:** 0.1  
**Status:** Initial Draft

## 1. Vision

weft aims to become an open, manufacturer-independent interoperability infrastructure for humanoid robotics.

Development will proceed incrementally, starting with data interoperability and expanding toward broader infrastructure capabilities.

## 2. Phase 1 — Initial Foundation (v0.1)

**Goal:** Establish a working data conversion pipeline.

Planned components:

- JSONL Reader
- Canonical Data Model
- weftdir Writer
- Basic structural validation
- Basic temporal validation
- Command-line interface
- Synthetic humanoid teleoperation datasets
- Automated tests

**Milestone:**

Successfully convert JSONL data into weftdir, validate the result, and read it back.

## 3. Phase 2 — Format Compatibility (v0.2)

**Goal:** Expand interoperability with existing robotics data ecosystems.

Potential development:

- ROS 2 rosbag2 support
- MCAP support
- Additional dataset Readers
- Additional output Writers
- Improved conversion reporting

## 4. Phase 3 — Advanced Data Representation (v0.3)

**Goal:** Improve the representation of complex humanoid robotics data.

Potential development:

- Coordinate frame representation
- Coordinate transformations
- Sensor calibration metadata
- Action and control data representation
- Advanced timestamp and clock mapping
- Improved data quality reporting

## 5. Phase 4 — Dataset Infrastructure (v0.4)

**Goal:** Improve support for larger and more complex datasets.

Potential development:

- Large-scale dataset storage
- Efficient indexing
- Streaming access
- Partial dataset loading
- Improved metadata management
- Dataset comparison and inspection tools

## 6. Phase 5 — Broader Infrastructure

**Goal:** Expand beyond basic data interoperability.

Long-term possibilities:

- Broader robot hardware interoperability
- Shared interfaces for robotics systems
- Integration with learning and inference infrastructure
- Common tools for humanoid robotics development
- Collaboration across manufacturers and research institutions

The exact scope of this phase will depend on technical progress and community needs.

## 7. Development Principles

Development will follow these principles:

- Implement a working foundation before expanding scope.
- Prefer simple and verifiable designs.
- Maintain compatibility where practical.
- Document changes to specifications.
- Use testing to validate implementation behavior.
- Welcome contributions from independent developers, companies, and research institutions.

## 8. Roadmap Flexibility

This roadmap represents current development intentions.

Phases, priorities, and technical details may change based on implementation results, feedback, and community contributions.
