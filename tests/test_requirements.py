from __future__ import annotations

import pytest

from engineering_crew.requirements import CATALOGUE, DEFAULT

CONSTRAINT_WORDS = ("prevent", "reject", "should not", "must not", "no more than", "only")


def test_the_default_is_in_the_catalogue() -> None:
    assert DEFAULT in CATALOGUE


@pytest.mark.parametrize("name", sorted(CATALOGUE))
def test_every_requirement_is_substantial(name: str) -> None:
    text = CATALOGUE[name].strip()
    assert len(text) > 300, f"{name} is too thin to design from"
    assert len(text.splitlines()) >= 5, name


@pytest.mark.parametrize("name", sorted(CATALOGUE))
def test_every_requirement_states_checkable_constraints(name: str) -> None:
    text = CATALOGUE[name].lower()
    assert any(word in text for word in CONSTRAINT_WORDS), f"{name} has no assertable constraint"


@pytest.mark.parametrize("name", sorted(CATALOGUE))
def test_no_requirement_carries_a_stray_placeholder(name: str) -> None:
    """CrewAI would try to interpolate it."""
    text = CATALOGUE[name]
    assert "{" not in text and "}" not in text, name


def test_requirements_are_distinct_domains() -> None:
    assert len({text.strip() for text in CATALOGUE.values()}) == len(CATALOGUE)
