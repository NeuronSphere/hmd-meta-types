"""``deserialize(decode_blobs=False)`` reads what ``serialize(encode_blobs=False)`` writes.

Engines receive a TransformInstance serialized with ``encode_blobs=False``
(mappings stay JSON) and must get its timestamps back as datetimes.
"""

from datetime import datetime, timezone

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
