# Changelog

## 2026-12-13

- feat: Go Deserialize takes options; DecodeBlobs(false) reads what RawCollections writes (REQ_DES_005)
- fix: Entity.deserialize(decode_blobs=False) reads what serialize(encode_blobs=False) writes

## 2026-10-27

- fix: an empty blob round-trips (b"" serializes to "" and reads back)

## 2026-10-26

- feat(go): Go meta-types runtime, held to Python by a golden corpus

## 2026-10-25

- test: tag existing tests baseline (conformance floor for the Go port)

## 2026-09-15

- feat: enhance discovery section in manifest.json with detailed entry points and capabilities

## 2026-07-08

- fix: pin six to 1.17.0

## 2025-10-21

- fix: converts internal_attributes keys to list for consistency in set_equals and __eq__ methods
- fix: updates set_equals and __eq__ methods to use internal attributes for comparison

## 2025-02-24

- feat: adds optional validation to python classes

## 2024-10-23

- fix: bumps deps for compatibility

## 2024-04-01

- fix: fixes ref_from check on serialize
- fix: fixes relationship serializing
- fix: fixes serializing entity with attributes of ref_from and ref_to

## 2022-09-12

- fix: fixes Relationship generic to accept Entity
- fix: fixes exports to better match python

## 2022-07-21

- fix: fixes __schema extra field error

## 2022-07-05

- fix: fixes deserializing in Python with __schema

## 2022-05-19

- fix: ignores _updated/_created on validation

## 2022-05-10

- feat: support the _updated and _created fields

## 2022-05-03

- fix: fixes encoding in serialize/deserialize

## 2022-04-05

- feat: adds default namespace name

## 2022-03-01

- feat: NEP022 dependency support

## 2022-02-24

- feat: NEP022 dependency support

## 2022-01-21

- fix: fixes typo
- feat: adds business_id to AttrDefinition

## 2021-11-18

- fix: allows passing in JSON string not encoded
- fix: fixes return type on relationship factory

## 2021-10-25

- fix: add jsonschema requirement
- feat: NEP6 schema support for mapping, collection fields

## 2021-10-20

- feat: update for NEP5
- test: fix tests
- feat: implementation of NEP5

## 2021-09-24

- feat: adding manifest files

## 2021-08-24

- feat: adds __schema to serialize functions

## 2021-08-23

- fix: fixes factory functions in TS

## 2021-08-19

- feat: add option to not encode blob fields

## 2021-08-05

- feat: adds set_equals method on Entity

## 2021-08-04

- feat: update engines to only pull rel to/from ids, not objects

## 2021-06-11

- feat: improving os agnosticism

## 2021-05-03

- feat: adds specific Noun/Relationship schema interfaces

## 2021-04-28

- fix: adds typescript relationship serialize from/to
- fix: fixes npm build script
- fix: suppresses unnecessary warnings
- fix: fixes version format
- feat: adds timestamp/blob support

## 2021-04-27

- feat: adds typescript Entity classes
- feat: adds typescript folder

## 2021-04-07

- fix: return statment in identifier
- fix: make test not UTC
- fix: make test not UTC
- feat: update to use Entity.deserialize, support blob types

## 2021-04-05

- fix: handle no timezone info make test classes look like generated

## 2021-04-01

- feat: add timestamp and epoc data types update tests

## 2021-02-17

- refactor: move noun, relationship

## 2021-02-13

- fix: unit test imports
- fix: move Noun, Relationship into entity.py for import reasons
- feat: add relationships to nouns

## 2021-02-01

- feat: add a __hash__

## 2021-01-28

- fix: catch null, required fields

## 2021-01-22

- refactor: add namespacename method
- refactor: fix up class methods

## 2021-01-21

- fix: change to ref_from from from_ref to match exiting
- fix: fix some unit tests
- refactor: major refactor of types

## 2021-01-15

- refactor: adding client support for relationships

## 2021-01-12

- fix: serialize from and to objects

## 2021-01-07

- fix: relationship serialization

## 2021-01-06

- feat: added support for relationships

## 2020-12-07

- feat: allow list of refs

## 2020-12-04

- feat: add identifier to serialize

## 2020-12-02

- fix: fix init method with identifier
- feat: add "identifier" attr to MetaType

## 2020-12-01

- refactor: add Reference to main __init__
- fix: fix Extension merge dunder attributes
- feat: add Reference in MetaType gen
- test: update attribute test case
- fix: fix Attribute nested optional prop setting
- feat: add Reference class
- fix: fix validate nonrequired nested props
- feat: add serialize function to Noun
- feat: add get_type_name to MetaTypes
- test: fix operation call in tests
- fix: fix operation call
- feat: export Extension and configuration
- feat: add extension config and Operation class

## 2020-11-30

- feat: add attribute required check
- fix: default get item to None
- fix: fix attribute validation
- feat: add method to get attribute definition
- test: remove pytest-mock from tests
- fix: add build_type_class to __init__.py
- feat: add build_type_class function to hide building MetaTypes
- refactor: refactor to remove json decoder

## 2020-11-24

- test: add missing tests
- feat: add extension mechanism
- feat: add get_attribute to Noun
- feat: add Noun base type and JSON decoder

## 2020-11-23

- feat: CU-getc20 initial commit
- feat: generate inital repo strucuture
