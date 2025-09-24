CREATE TABLE IF NOT EXISTS rr (
    event_time DateTime,
    value Float64
) ENGINE = MergeTree()
ORDER BY event_time;

CREATE TABLE IF NOT EXISTS hr (
    event_time DateTime,
    value UInt32
) ENGINE = MergeTree()
ORDER BY event_time;
