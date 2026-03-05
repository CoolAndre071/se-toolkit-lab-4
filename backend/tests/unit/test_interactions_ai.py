"""Additional unit tests for interaction edge cases and boundaries."""

from datetime import datetime, timezone

import pytest
from pydantic import ValidationError

from app.models.interaction import InteractionLog, InteractionLogCreate
from app.routers.interactions import filter_by_max_item_id


def _make_log(id: int, learner_id: int, item_id: int) -> InteractionLog:
    return InteractionLog(id=id, learner_id=learner_id, item_id=item_id, kind="attempt")


# DISCARDED: This test just logically can't be done
# def test_filter_with_zero_max_item_id_includes_only_non_positive_item_ids() -> None:
#     interactions = [_make_log(1, 1, -1), _make_log(2, 1, 0), _make_log(3, 1, 1)]
#     result = filter_by_max_item_id(interactions=interactions, max_item_id=0)
#     assert [interaction.id for interaction in result] == [1, 2]


# KEPT: Covers the empty-list edge case, not tested elsewhere
def test_filter_returns_empty_when_no_items_meet_threshold() -> None:
    interactions = [_make_log(1, 1, 2), _make_log(2, 1, 3)]
    result = filter_by_max_item_id(interactions=interactions, max_item_id=1)
    assert result == []

# KEPT: Logically corect
def test_filter_returns_all_items_for_large_threshold() -> None:
    interactions = [_make_log(1, 1, 1), _make_log(2, 1, 2), _make_log(3, 1, 3)]
    result = filter_by_max_item_id(interactions=interactions, max_item_id=10**9)
    assert result == interactions