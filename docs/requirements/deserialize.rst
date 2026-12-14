.. Deserialization requirements

Deserialization
===============

.. req:: Read input the way json.loads and deserialize do
    :id: HMD_META_TYPES_REQ_DES_001
    :status: implemented

    ``Deserialize`` shall parse JSON as ``json.loads`` does (key order kept, a
    repeated key's last value, NaN and Infinity accepted, integers of any size,
    ``1`` an int and ``1.0`` a float) and decode attributes as
    ``Entity.deserialize`` does: only truthy values are decoded, so an empty
    ``[]`` or ``{}`` passes through as it is, and ``__schema`` is dropped. The
    one exception is a blob's empty string, which is decoded
    (:need:`HMD_META_TYPES_REQ_DES_004`).

.. req:: Parse timestamps like dateutil's isoparse
    :id: HMD_META_TYPES_REQ_DES_002
    :status: implemented

    Timestamps shall be parsed as ``dateutil.parser.isoparse`` (2.8.2) parses
    them: common, week and ordinal dates; any single separator character; times
    with or without colons; fractions with ``.`` or ``,`` truncated to
    microseconds; hour 24; ``Z`` and ``±HH``, ``±HHMM``, ``±HH:MM`` offsets, a
    zero offset being UTC.

.. req:: Decode base64 as Python does
    :id: HMD_META_TYPES_REQ_DES_003
    :status: implemented

    Base64 shall decode as ``base64.b64decode`` with ``validate=False``:
    characters outside the alphabet are skipped, decoding stops at the first
    complete padding, and a truncated quad is an error. Decoded collection and
    mapping bytes shall be read as Latin-1 text before parsing.

.. req:: An empty blob round-trips
    :id: HMD_META_TYPES_REQ_DES_004
    :status: implemented

    Python and Go shall deserialize a blob attribute whose value is the empty
    string ``""`` to empty bytes (``b""``), so ``b""`` serializes to ``""`` and
    reads back unchanged. Until 2026-10-27 Python skipped decoding the falsy
    ``""`` and rejected it as a ``str``, answering HTTP 500 in services
    (:need:`HMD_META_TYPES_ISSUE_001`). The corpus case ``blob_empty`` pins it for
    Go; ``src/python/test/test_blob.py`` and ``test_corpus.py`` pin it for Python.

.. req:: Read mappings and collections written as plain JSON
    :id: HMD_META_TYPES_REQ_DES_005
    :status: approved

    Goal: Go can read back what ``Serialize(RawCollections())`` writes, as
    Python's ``deserialize(decode_blobs=False)`` reads what
    ``serialize(encode_blobs=False)`` writes (hmd-meta-types ``50e860d``).
    Append-only record files keep mappings and collections readable as
    JSON (hmd-lang-work NERD003, NEP062 *Record format*), and today Go
    refuses them: ``collection must be base64 text, got array``.

    ``Deserialize`` and ``DeserializeValue`` shall take variadic options
    (``opts ...DeserializeOption``), so every existing call compiles
    unchanged and keeps decoding base64 by default. The option
    ``DecodeBlobs(false)`` mirrors Python's ``decode_blobs=False``
    exactly: mapping and collection attributes are taken as the JSON value
    they already are, with no base64 step; blobs are still base64-decoded
    and timestamps still parsed. A mapping or collection that is a string
    under ``DecodeBlobs(false)`` is a decode error naming the attribute,
    never guessed at.

    Out of scope: changing any default; reading a file that mixes both
    forms (the writer chooses one form for a file).

    Acceptance: for every corpus case, ``Serialize(RawCollections())``
    read back with ``Deserialize(def, data, DecodeBlobs(false))`` equals
    the original entity, and Python's ``deserialize(decode_blobs=False)``
    reads the same bytes to an equal entity; ``Deserialize`` with no
    options behaves as before on every corpus case.

    Verified by Go tests ``TestDecodeBlobsFalseRoundTripsCorpus`` and
    ``TestDecodeBlobsFalseRejectsBase64String`` in
    ``src/go/metatypes/corpus_test.go`` (``go test ./...``), and for Python
    by ``src/python/test/test_deserialize_decode_blobs.py``.
