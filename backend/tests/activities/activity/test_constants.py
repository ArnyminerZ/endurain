"""Tests for the activity-type constants and mapping helpers.

Relocated from ``tests/activities/activity/test_utils*`` when the activity-type
mapping helpers moved into ``activity/constants.py`` (co-located with the maps).
"""

from modules.activities.activity.constants import (
    ACTIVITY_ID_TO_NAME,
    ACTIVITY_NAME_TO_ID,
    ACTIVITY_TYPES_BY_SPORT,
    define_activity_type,
    is_step_cadence_type,
    set_activity_name_based_on_activity_type,
)


class TestDefineActivityType:
    def test_known_type_returns_id(self):
        assert define_activity_type("Run") == 1
        assert define_activity_type("run") == 1
        assert define_activity_type("Ride") == 4
        assert define_activity_type("Walk") == 11

    def test_known_alias_returns_id(self):
        assert define_activity_type("Cycling") == 4
        assert define_activity_type("Swim") == 8
        assert define_activity_type("Trail") == 2

    def test_unknown_type_returns_default(self):
        assert define_activity_type("Skydiving") == 10

    def test_non_string_input_returns_default(self):
        assert define_activity_type(123) == 10
        assert define_activity_type(None) == 10


class TestSetActivityNameBasedOnActivityType:
    def test_known_type_returns_name_with_workout_suffix(self):
        assert set_activity_name_based_on_activity_type(1) == "Run workout"
        assert set_activity_name_based_on_activity_type(4) == "Ride workout"

    def test_workout_type_returns_workout(self):
        assert set_activity_name_based_on_activity_type(10) == "Workout"

    def test_unknown_type_returns_workout(self):
        assert set_activity_name_based_on_activity_type(999) == "Workout"


class TestActivityIdToName:
    def test_mapping_contains_common_types(self):
        assert ACTIVITY_ID_TO_NAME[1] == "Run"
        assert ACTIVITY_ID_TO_NAME[4] == "Ride"
        assert ACTIVITY_ID_TO_NAME[11] == "Walk"
        assert ACTIVITY_ID_TO_NAME[19] == "Strength training"
        assert ACTIVITY_ID_TO_NAME[47] == "Jump rope"

    def test_unknown_id(self):
        assert 999 not in ACTIVITY_ID_TO_NAME


class TestActivityNameToId:
    def test_contains_known_mappings(self):
        assert ACTIVITY_NAME_TO_ID["running"] == 1
        assert ACTIVITY_NAME_TO_ID["cycling"] == 4
        assert ACTIVITY_NAME_TO_ID["swim"] == 8
        assert ACTIVITY_NAME_TO_ID["hike"] == 12
        assert ACTIVITY_NAME_TO_ID["yoga"] == 14
        assert ACTIVITY_NAME_TO_ID["strength_training"] == 19
        assert ACTIVITY_NAME_TO_ID["hiit"] == 46
        assert ACTIVITY_NAME_TO_ID["jump_rope"] == 47
        assert ACTIVITY_NAME_TO_ID["jumprope"] == 47
        assert ACTIVITY_NAME_TO_ID["indoor_running"] == 40

    def test_unknown_name_not_in_mapping(self):
        assert "skydiving" not in ACTIVITY_NAME_TO_ID


class TestForkActivityTypes:
    """Climbing, mountaineering and dog walk types added in this fork."""

    def test_ids_to_names(self):
        assert ACTIVITY_ID_TO_NAME[1000] == "Rock climbing"
        assert ACTIVITY_ID_TO_NAME[1001] == "Bouldering"
        assert ACTIVITY_ID_TO_NAME[1002] == "Mountaineering"
        assert ACTIVITY_ID_TO_NAME[1003] == "Indoor climbing"
        assert ACTIVITY_ID_TO_NAME[1004] == "Dog walk"

    def test_names_to_ids(self):
        assert ACTIVITY_NAME_TO_ID["rock_climbing"] == 1000
        assert ACTIVITY_NAME_TO_ID["climbing"] == 1000
        assert ACTIVITY_NAME_TO_ID["bouldering"] == 1001
        assert ACTIVITY_NAME_TO_ID["mountaineering"] == 1002
        assert ACTIVITY_NAME_TO_ID["indoor_climbing"] == 1003
        assert ACTIVITY_NAME_TO_ID["dog_walk"] == 1004
        assert ACTIVITY_NAME_TO_ID["dogwalk"] == 1004

    def test_dog_walk_counts_as_walk(self):
        assert 1004 in ACTIVITY_TYPES_BY_SPORT["walk"]


class TestIsStepCadenceType:
    def test_running_walking_hiking_and_snowshoeing_types(self):
        for type_id in (1, 2, 3, 34, 40, 11, 31, 12, 44):
            assert is_step_cadence_type(type_id) is True

    def test_other_types(self):
        for type_id in (4, 8, 13, 15, None):
            assert is_step_cadence_type(type_id) is False
