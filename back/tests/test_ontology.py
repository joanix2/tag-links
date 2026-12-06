"""The ontology file must stay in line with the code (no database needed)."""
from pathlib import Path

import pytest
import yaml

from src.controllers.tag_controller import SYSTEM_TAGS
from src.models.api_token import APIToken
from src.models.file import File
from src.models.tag import Tag
from src.models.url import DOCUMENT_TYPES, URL
from src.models.user import User

pytestmark = pytest.mark.unit

ONTOLOGY = yaml.safe_load(
    (Path(__file__).resolve().parents[2] / "architecture" / "ontology.yaml").read_text(encoding="utf-8")
)
MODELS = {"User": User, "URL": URL, "File": File, "Tag": Tag, "APIToken": APIToken}


@pytest.mark.parametrize("name", sorted(MODELS))
def test_class_properties_match_the_pydantic_model(name):
    declared = set(ONTOLOGY["classes"][name]["properties"])
    actual = set(MODELS[name].model_fields)
    assert declared == actual, f"{name}: ontology {sorted(declared ^ actual)} differ from the model"


def test_every_ontology_class_is_covered():
    assert set(ONTOLOGY["classes"]) == set(MODELS)


def test_relations_only_link_declared_classes():
    classes = set(ONTOLOGY["classes"])
    for name, relation in ONTOLOGY["relations"].items():
        for end in ("from", "to"):
            value = relation[end]
            ends = value if isinstance(value, list) else [value]
            assert set(ends) <= classes, f"{name}.{end} names an unknown class"


def test_document_types_match_the_backend():
    assert ONTOLOGY["vocabularies"]["document_types"] == DOCUMENT_TYPES


def test_system_tag_names_match_the_backend():
    assert ONTOLOGY["vocabularies"]["system_tag_names"] == [tag["name"] for tag in SYSTEM_TAGS]


def test_every_constraint_and_gap_has_an_id_and_statement():
    for item in ONTOLOGY["constraints"] + ONTOLOGY["gaps"]:
        assert item["id"] and item["statement"]
