import json
import logging
from dataclasses import dataclass, field, asdict, fields, replace


logging.basicConfig(
    level=logging.WARNING,
    format="%(levelname)s: %(message)s"
)


@dataclass
class Config:
    host: str = 'localhost'
    port: int = 8080
    debug: bool = False
    tags: list = field(default_factory=list)

    @classmethod
    def from_dict(cls, data):
        # Get valid field names
        valid_fields = {f.name for f in fields(cls)}

        # Find unknown keys
        unknown_keys = set(data.keys()) - valid_fields

        if unknown_keys:
            unknown = ', '.join(sorted(unknown_keys))
            logging.warning("ignoring unknown config keys: %s", unknown)

        # Keep only valid keys
        clean_data = {
            key: value
            for key, value in data.items()
            if key in valid_fields
        }

        return cls(**clean_data)

    def to_json(self):
        return json.dumps(asdict(self))


text = '{"host": "prod.db", "port": 5432, "extra": 1}'

data = json.loads(text)

cfg = Config.from_dict(data)

print(cfg)

# Create a copy with debug changed
new_cfg = replace(cfg, debug=True)

print(new_cfg.debug)

# Convert configuration to JSON
print(cfg.to_json())