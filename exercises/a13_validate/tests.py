order = {"type": "object", "required": ["customer", "items"], "additionalProperties": False,
         "properties": {"customer": {"type": "string"},
                        "priority": {"type": "string", "enum": ["low", "normal", "high"]},
                        "items": {"type": "array", "items": {"type": "object", "required": ["sku", "qty"],
                                  "properties": {"sku": {"type": "string"}, "qty": {"type": "integer"}, "price": {"type": "number"}}}}}}
good = {"customer": "Li", "priority": "high", "items": [{"sku": "A1", "qty": 2, "price": 9.5}, {"sku": "B2", "qty": 1, "price": 3}]}
assert validate(order, good) == []

def paths(v): return sorted(e.split(" ")[0].rstrip(":") for e in validate(order, v))
assert paths({"items": []}) == ["$"], "a missing required field is reported at the object"
assert "customer" in validate(order, {"items": []})[0]
assert paths({"customer": "Li", "items": [], "note": "x"}) == ["$"], "additionalProperties: False"
assert paths({"customer": "Li", "priority": "urgent", "items": []}) == ["$.priority"]
assert paths({"customer": "Li", "items": [{"sku": "A1", "qty": 2}, {"sku": "B2", "qty": "1"}]}) == ["$.items[1].qty"]
assert paths({"customer": "Li", "items": [{"sku": "A1", "qty": True}]}) == ["$.items[0].qty"], "a bool is not an integer"
assert paths({"customer": 7, "items": "none"}) == ["$.customer", "$.items"]
assert validate({"type": "number"}, 3) == [] and validate({"type": "number"}, 3.5) == [] and validate({"type": "number"}, False) != []
assert validate({"type": "integer"}, 3.5) != [] and validate({"type": "boolean"}, True) == []
assert validate({"type": "object", "properties": {"a": {"type": "string"}}}, {"b": 1}) == [], "extra fields are allowed by default"
assert len(validate(order, "not an object")) == 1
print("ok")
