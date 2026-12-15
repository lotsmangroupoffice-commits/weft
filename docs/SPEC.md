## 3. JSONL Record Format

The initial JSONL format uses one JSON object per line.

Each record must contain a `record_type` field identifying its type.

The four supported record types are:

- `dataset`
- `episode`
- `stream`
- `observation`

### 3.1 Dataset Record

Defines the dataset.

```json
{
  "record_type": "dataset",
  "dataset_id": "dataset_001",
  "schema_version": "0.1",
  "name": "Example Teleoperation Dataset"
}
```

Required fields:

- `record_type`
- `dataset_id`
- `schema_version`

### 3.2 Episode Record

Defines a recording session belonging to a Dataset.

```json
{
  "record_type": "episode",
  "dataset_id": "dataset_001",
  "episode_id": "episode_001",
  "name": "Example Episode"
}
```

Required fields:

- `record_type`
- `dataset_id`
- `episode_id`

### 3.3 Stream Record

Defines a logical data stream belonging to an Episode.

```json
{
  "record_type": "stream",
  "dataset_id": "dataset_001",
  "episode_id": "episode_001",
  "stream_id": "joint_position",
  "stream_type": "joint_position",
  "unit": "rad"
}
```

Required fields:

- `record_type`
- `dataset_id`
- `episode_id`
- `stream_id`
- `stream_type`

`unit` is optional and should be provided when applicable.

### 3.4 Observation Record

Defines an individual data sample belonging to a Stream.

```json
{
  "record_type": "observation",
  "dataset_id": "dataset_001",
  "episode_id": "episode_001",
  "stream_id": "joint_position",
  "observation_id": "obs_001",
  "timestamp": {
    "time_ns": "1000000000",
    "time_scale": "MONOTONIC",
    "clock_domain_id": "robot_clock",
    "clock_origin_id": "recording_start"
  },
  "data": {
    "joint_1": 0.52,
    "joint_2": -0.31
  }
}
```

Required fields:

- `record_type`
- `dataset_id`
- `episode_id`
- `stream_id`
- `observation_id`
- `timestamp`
- `data`

### 3.5 Record Ordering

For the initial JSONL implementation, records must appear in the following order:

1. Dataset record
2. Episode records
3. Stream records
4. Observation records

A parent record must appear before any record referencing it.

Observations belonging to different streams may be interleaved.

### 3.6 Identifier Rules

Identifiers must be unique within their respective scopes.

- `dataset_id`: Unique within the dataset.
- `episode_id`: Unique within its Dataset.
- `stream_id`: Unique within its Episode.
- `observation_id`: Unique within its Stream.

Every child record must reference an existing parent.

### 3.7 Data Preservation

Readers must preserve the original observation values and timestamp information.

Unsupported fields should not be silently discarded. Where preservation is not possible, the conversion process must report the limitation.
