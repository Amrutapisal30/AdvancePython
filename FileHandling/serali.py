import json
from .decoder import JSONDecoder, JSONDecodeError
data = {"name": "Amruta", "age": 25, "city": "Pune"}

# Serialize to JSON string
json_data = json.dumps(data)
print(json_data)