# weft Architecture

**Version:** 0.1  
**Status:** Initial Draft

## 1. Overview

weft uses a modular architecture designed to separate input format handling, data representation, validation, and output storage.

The central component is the Canonical Data Model.

It provides a common representation that allows different data formats to interoperate without requiring direct conversion between every format.

## 2. System Architecture

```text
       Input Data
           |
           v
    +-------------+
    |   Reader    |
    +-------------+
           |
           v
    +----------------------+
    | Canonical Data Model|
    +----------------------+
           |
           v
    +-------------+
    |  Validator  |
    +-------------+
           |
           v
    +-------------+
    |   Writer    |
    +-------------+
           |
           v
       Output Data
```

## 3. Core Components

### 3.1 Reader

The Reader loads data from a supported source format and converts it into the Canonical Data Model.

Initial implementation:

- JSONL Reader

Future possibilities:

- ROS 2 rosbag2 Reader
- MCAP Reader
- Additional dataset format Readers

### 3.2 Canonical Data Model

The Canonical Data Model is the central representation used throughout weft.

It defines the common structure for:

- Dataset
- Episode
- Stream
- Observation

The model is designed to preserve timestamps, units, source information, and data relationships.

### 3.3 Validator

The Validator checks whether data conforms to the weft specification.

Initial validation includes:

- Structural validation
- Required field checks
- Identifier consistency
- Timestamp checks
- Basic temporal consistency

Validation should report errors and warnings without silently modifying source data.

### 3.4 Writer

The Writer converts the Canonical Data Model into an output format.

Initial implementation:

- weftdir Writer

Future possibilities include additional storage and dataset formats.

## 4. Data Flow

The initial conversion process is:

1. Read JSONL input.
2. Parse typed records.
3. Construct the Canonical Data Model.
4. Validate the resulting data.
5. Write the dataset into weftdir.
6. Read the output again to verify its structure.

The initial implementation prioritizes correctness and reproducibility.

## 5. Command-Line Interface

The initial implementation is intended to provide two main operations:

```bash
weft validate <dataset>
```

Validate an existing weft dataset.

```bash
weft convert <input> --output <directory>
```

Convert supported input data into weftdir.

Exact command behavior and options will be defined by the reference implementation.

## 6. Modularity

Readers and Writers are separated from the Canonical Data Model.

This allows new formats to be added without redesigning the entire conversion pipeline.

The initial version will use a simple internal structure rather than a complex plugin framework.

## 7. Platform and Integration

Linux is the primary development and target environment.

The architecture is intended to coexist with existing robotics software ecosystems, including ROS 2.

The initial implementation does not replace robotics middleware, hardware drivers, or robot control systems.

## 8. Future Architecture

Potential future components include:

- Additional Readers and Writers
- Coordinate frame management
- Action and control data representation
- Clock synchronization and mapping
- Calibration metadata management
- Large-scale dataset storage and indexing
- Broader humanoid robotics infrastructure

These components are future development directions and are not required by v0.1.
