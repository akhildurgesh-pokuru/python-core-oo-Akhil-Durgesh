# 10.4 Application Configuration Loader

## Objective
Create a configuration dataclass that loads data from dictionaries, ignores unknown keys, converts configurations into JSON, and creates modified copies.

## Problem Description
An application receives configuration data from a JSON server. Sometimes extra or unknown keys appear after software upgrades. The application should ignore these keys instead of crashing.

## Concepts Used
- `@dataclass`
- `field(default_factory=list)`
- `fields()`
- `asdict()`
- `replace()`
- JSON serialization
- Logging

## Implementation

The `Config` class contains:
- `host`: Defaults to `localhost`.
- `port`: Defaults to `8080`.
- `debug`: Defaults to `False`.
- `tags`: Defaults to an empty list.

**from_dict()**

- Accepts configuration data as a dictionary.
- Checks valid dataclass fields using `fields()`.
- Ignores unknown keys and logs a warning.

**to_json()**

- Uses `asdict()` to convert the object into a dictionary.
- Uses `json.dumps()` to convert the dictionary into JSON.

**replace()**

- Creates a new configuration object with modified values.
- Does not modify the original configuration.

## Sample Input

```python
text = '{"host": "prod.db", "port": 5432, "extra": 1}'

cfg = Config.from_dict(json.loads(text))

print(cfg)
print(replace(cfg, debug=True).debug)
```

## Sample Output

```text
WARNING: ignoring unknown config keys: extra
Config(host='prod.db', port=5432, debug=False, tags=[])
True
```

## How to Run

```bash
python config_loader.py
```

## Learning Outcome
Learned how to safely load configurations, ignore unknown fields, serialize dataclasses, and create modified copies.