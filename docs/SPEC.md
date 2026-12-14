# weft Specification

**Version:** 0.1  
**Status:** Initial Draft

## 1. Purpose

This document defines the initial data model and interoperability principles of weft.

weft aims to provide a common data representation for humanoid robot teleoperation datasets, independent of robot manufacturers and source formats.

The initial specification focuses on a minimal, practical data interchange foundation.

## 2. Core Data Model

The initial data model consists of four primary components.

| Component | Description |
|---|---|
| Dataset | A collection of recorded data |
| Episode | A single recording session or continuous task segment |
| Stream | A logical sequence of recorded data |
| Observation | An individual recorded data sample |

The general hierarchy is:

```text
Dataset
  └── Episode
       └── Stream
            └── Observation
```

## 3. Data Representation

The initial input format is JSONL (JSON Lines).

Each line represents one typed record.

The `record_type` field identifies the record type.

Initial record types:

- `dataset`
- `episode`
- `stream`
- `observation`

Records must contain the identifiers needed to associate them with their parent Dataset, Episode, or Stream.

The exact required fields and validation rules will be defined by the v0.1 JSON Schemas.

## 4. Time Representation

Timestamps must preserve their original time information.

The initial timestamp representation uses:

- `time_ns`: Timestamp in nanoseconds, represented as a decimal string.
- `time_scale`: Time scale or time basis.
- `clock_domain_id`: Identifier of the clock domain.
- `clock_origin_id`: Identifier of the clock origin.
- `uncertainty_ns`: Optional timestamp uncertainty in nanoseconds.

Supported time scales:

- UTC
- TAI
- MONOTONIC
- SOURCE_DEFINED

Original timestamps must not be silently modified during conversion.

## 5. Units and Coordinate Frames

Measurements should include explicit units.

Coordinate-dependent data should identify its coordinate frame.

SI units are preferred where applicable.

The initial version does not define a complete coordinate transformation system.

## 6. Data Integrity

The data model must distinguish between:

- Measured values
- Invalid values
- Missing values
- Derived values

Missing or invalid information must not be silently represented as valid measurements.

Source information should be preserved wherever possible.

## 7. weftdir

`weftdir` is the reference directory-based output format for the initial implementation.

It provides a practical way to store and exchange datasets using the weft canonical data model.

The reference implementation will define its initial directory structure and file organization.

## 8. Validation

The initial validator checks:

- Record structure
- Required fields
- Identifier consistency
- Timestamp validity
- Basic temporal consistency
- Data type and payload validity

Validation results should report detected problems rather than silently modifying the source data.

## 9. Initial Scope and Limitations

Version 0.1 focuses on:

- JSONL input
- Canonical Data Model
- weftdir output
- Basic validation

The following are outside the initial implementation scope:

- Advanced clock synchronization and mapping
- Coordinate transformation systems
- Full action lifecycle representation
- Advanced interpolation and resampling
- Large-scale distributed storage

These may be addressed in future versions.

## 10. Versioning

The specification will evolve incrementally.

Changes to the canonical data model and record structure should be documented and versioned to maintain interoperability.
