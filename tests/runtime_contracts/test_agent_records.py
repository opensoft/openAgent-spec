"""Structural checks for the draft agent records. Signatures are verified in the code leg."""
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[2]
RECORDS = ["issuing-key", "agent-id", "status-statement"]


def validator(name):
    schema = json.loads((ROOT / "contracts" / f"{name}-v0.schema.json").read_text())
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema)


def example(name):
    return json.loads((Path(__file__).parent / "examples" / f"{name}.json").read_text())


def rejects(name, value):
    assert list(validator(name).iter_errors(value)), "unexpectedly accepted"


@pytest.mark.parametrize("name", RECORDS)
def test_exact_fields(name):
    value = example(name)
    validator(name).validate(value)
    for field in value:
        rejects(name, {k: v for k, v in value.items() if k != field})
    for extra in ("permission", "score", "private_key"):
        rejects(name, {**value, extra: "x"})
    rejects(name, {**value, "profile": "unknown"})
    rejects(name, {**value, "alg": "none"})


@pytest.mark.parametrize("name", RECORDS)
def test_no_trailing_newline(name):
    value = example(name)
    for field, content in value.items():
        if isinstance(content, str) and field != "id":
            rejects(name, {**value, field: content + "\n"})


@pytest.mark.parametrize("number", [10427, "10427", "1.3.6.1.4.1.32473.1.010427", "2.25.1.2.3"])
def test_number_is_the_full_text_form(number):
    rejects("agent-id", {**example("agent-id"), "agent_number": number})


@pytest.mark.parametrize("name", ["W-17", "Example-Works/W-17", "example-works/", "a/b/c"])
def test_agent_name_has_an_organization(name):
    rejects("agent-id", {**example("agent-id"), "agent_name": name})


def test_an_ended_key_is_never_the_signed_out_copy():
    value = example("status-statement")
    rejects("status-statement", {**value, "copy_key_usable": False})
    ended = {**value, "copy_key_usable": False, "signed_out": False}
    validator("status-statement").validate(ended)
    rejects("status-statement", {**ended, "confirmations_overdue": True})
