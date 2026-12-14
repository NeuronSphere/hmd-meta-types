"""``deserialize(decode_blobs=False)`` reads what ``serialize(encode_blobs=False)`` writes.

Engines receive a TransformInstance serialized with ``encode_blobs=False``
(mappings stay JSON) and must get its timestamps back as datetimes.
"""

import importlib.util
import json
import math
from datetime import datetime, timezone
from pathlib import Path

import pytest

from hmd_meta_types import Entity


def test_unencoded_round_trip_restores_timestamps_and_mappings(anoun):
    ts = datetime(2026, 12, 13, 13, 48, 32, tzinfo=timezone.utc)
    entity = anoun(
        field1="x",
        timestampfield=ts,
        dictfield={"a": 1},
        listfield=[1, 2],
        blobfield=b"\x00\xff",
    )
    data = entity.serialize(encode_blobs=False)
    assert data["dictfield"] == {"a": 1}

    back = Entity.deserialize(anoun, data, decode_blobs=False)

    assert back.timestampfield == ts
    assert back.dictfield == {"a": 1}
    assert back.listfield == [1, 2]
    assert back.blobfield == b"\x00\xff"


def test_default_still_decodes_encoded_mappings(anoun):
    entity = anoun(field1="x", dictfield={"a": 1})
    assert Entity.deserialize(anoun, entity.serialize()).dictfield == {"a": 1}


# HMD_META_TYPES_REQ_DES_005: the corpus, raw. Python reads its own raw
# serialization, the same bytes Go writes with RawCollections (Go is held to
# Python's golden byte for byte), back to an equal entity.

_ROOT = Path(__file__).resolve().parents[3]
_CORPUS = _ROOT / "testdata" / "corpus"
_spec = importlib.util.spec_from_file_location(
    "corpus_golden", _ROOT / "tools" / "corpus" / "golden.py"
)
_golden = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_golden)
_CLASSES = _golden.load_classes()
_ACCEPTED = [
    c
    for c in json.loads((_CORPUS / "cases.json").read_text())
    if not (_CORPUS / "golden" / f"{c['name']}.error").exists()
]


def _has_nan(value):
    if isinstance(value, float):
        return math.isnan(value)
    if isinstance(value, dict):
        return any(_has_nan(v) for v in value.values())
    if isinstance(value, list):
        return any(_has_nan(v) for v in value)
    return False


@pytest.mark.parametrize("case", _ACCEPTED, ids=[c["name"] for c in _ACCEPTED])
def test_decode_blobs_false_round_trips_corpus(case):
    cls = _CLASSES[case["entity"]]
    entity = Entity.deserialize(cls, json.loads(case["input"]))
    raw = json.dumps(entity.serialize(include_schema=True, encode_blobs=False))
    data = json.loads(raw)
    if _has_nan(data):
        pytest.skip("NaN is never equal to itself")
    back = Entity.deserialize(cls, data, decode_blobs=False)
    assert back == entity
