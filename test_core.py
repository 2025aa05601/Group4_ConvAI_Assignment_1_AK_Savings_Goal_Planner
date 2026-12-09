"""
Unit tests for the Savings Goal Planner.

Test coverage:
    1. Savings goal calculations
    2. Updating existing goals
    3. Missing information handling
    4. Invalid input validation
    5. Boundary conditions
    6. Multi-turn conversation handling
    7. State preservation
"""

from decimal import Decimal

import pytest

from core import Plan, process_message


# ============================================================
# 1. TEST FIXTURES
# ============================================================

@pytest.fixture
def base_plan():
    """Provide a standard savings plan for testing."""
    return Plan(
        target=Decimal("100000"),
        current=Decimal("20000"),
        months=8
    )


@pytest.fixture
def empty_plan():
    """Provide an empty savings plan."""
    return Plan()


# ============================================================
# 2. HELPER FUNCTIONS
# ============================================================

def assert_plan_state(
    state,
    target,
    current,
    months,
    monthly,
    progress
):
    """
    Validate the complete savings plan state.

    Checks:
        - Target amount
        - Current savings
        - Timeline
        - Monthly contribution
        - Savings progress
    """

    assert state.target == target
    assert state.current == current
    assert state.months == months

    summary = state.summary()

    assert summary["monthly"] == monthly

    assert abs(
        summary["progress"] - progress
    ) < Decimal("0.0001")


# ============================================================
# 3. MAIN FUNCTIONAL TEST CASES
# ============================================================

class TestSavingsGoalCalculations:

    @pytest.mark.parametrize(
        "message, expected",
        [
            pytest.param(
                (
                    "My savings target is ₹1,00,000. "
                    "I have already saved ₹20,000, "
                    "and I want to achieve this in 8 months."
                ),
                (
                    Decimal("100000"),
                    Decimal("20000"),
                    8,
                    Decimal("10000"),
                    Decimal("20")
                ),
                id="create_savings_goal"
            ),

            pytest.param(
                "Change my savings target to ₹1,20,000.",
                (
                    Decimal("120000"),
                    Decimal("20000"),
                    8,
                    Decimal("12500"),
                    Decimal("16.66666666666666666666666667")
                ),
                id="update_target_amount"
            ),

            pytest.param(
                "I have now saved ₹40,000.",
                (
                    Decimal("100000"),
                    Decimal("40000"),
                    8,
                    Decimal("7500"),
                    Decimal("40")
                ),
                id="update_current_savings"
            ),

            pytest.param(
                "I want to achieve my goal in 10 months instead.",
                (
                    Decimal("100000"),
                    Decimal("20000"),
                    10,
                    Decimal("8000"),
                    Decimal("20")
                ),
                id="update_savings_timeline"
            ),
        ]
    )
    def test_main_scenarios(
        self,
        base_plan,
        message,
        expected
    ):
        """Verify savings calculations for common scenarios."""

        state, reply = process_message(
            base_plan,
            message
        )

        assert_plan_state(state, *expected)

        assert isinstance(reply, str)
        assert reply.strip()


# ============================================================
# 4. MISSING INFORMATION TEST CASES
# ============================================================

class TestMissingInformation:

    def test_missing_current_savings_and_timeline(
        self,
        empty_plan
    ):
        """Verify that missing information is requested."""

        state, reply = process_message(
            empty_plan,
            "I want to save ₹1,50,000."
        )

        assert state.target == Decimal("150000")
        assert state.current is None
        assert state.months is None

        assert "current savings" in reply.lower()
        assert "number of months" in reply.lower()


# ============================================================
# 5. INVALID INPUT TEST CASES
# ============================================================

class TestInvalidInputs:

    @pytest.mark.parametrize(
        "message",
        [
            pytest.param(
                "Target is -100",
                id="negative_target"
            ),
            pytest.param(
                "in -2 months",
                id="negative_timeline"
            ),
            pytest.param(
                "in 1.5 months",
                id="fractional_timeline"
            ),
        ]
    )
    def test_invalid_inputs_preserve_state(
        self,
        base_plan,
        message
    ):
        """Invalid input must not modify the existing plan."""

        original_state = (
            base_plan.target,
            base_plan.current,
            base_plan.months
        )

        state, reply = process_message(
            base_plan,
            message
        )

        assert (
            state.target,
            state.current,
            state.months
        ) == original_state

        assert "not been changed" in reply.lower()


    def test_zero_months_rejected(self, base_plan):
        """A timeline of zero months must be rejected."""

        state, reply = process_message(
            base_plan,
            "I want to achieve my savings goal in 0 months."
        )

        assert state == base_plan
        assert "at least 1" in reply.lower()


# ============================================================
# 6. BOUNDARY VALUE TEST CASES
# ============================================================

class TestBoundaryConditions:

    def test_goal_achieved_without_timeline(
        self,
        empty_plan
    ):
        """Verify behavior when savings already meet the goal."""

        state, reply = process_message(
            empty_plan,
            (
                "My target is ₹2,00,000 and "
                "I have already saved ₹2,00,000."
            )
        )

        summary = state.summary()

        assert summary["remaining"] == Decimal("0")
        assert summary["progress"] == Decimal("100")
        assert summary["monthly"] == Decimal("0")

        assert "goal achieved" in reply.lower()


    def test_savings_exceed_target(self):
        """Verify calculations when savings exceed the target."""

        plan = Plan(
            target=Decimal("100"),
            current=Decimal("150"),
            months=2
        )

        state, _ = process_message(
            plan,
            "In 4 months"
        )

        summary = state.summary()

        assert state.months == 4
        assert summary["remaining"] == Decimal("0")
        assert summary["monthly"] == Decimal("0")
        assert summary["progress"] == Decimal("100")


    def test_zero_current_savings(self):
        """Verify calculations when no savings exist."""

        plan = Plan(
            target=Decimal("100000"),
            current=Decimal("0"),
            months=10
        )

        summary = plan.summary()

        assert summary["remaining"] == Decimal("100000")
        assert summary["monthly"] == Decimal("10000")
        assert summary["progress"] == Decimal("0")


    def test_minimum_valid_timeline(self):
        """Verify calculation for a one-month timeline."""

        plan = Plan(
            target=Decimal("10000"),
            current=Decimal("2000"),
            months=1
        )

        summary = plan.summary()

        assert summary["remaining"] == Decimal("8000")
        assert summary["monthly"] == Decimal("8000")
        assert summary["progress"] == Decimal("20")


# ============================================================
# 7. MULTI-TURN CONVERSATION TEST CASES
# ============================================================

class TestConversationHandling:

    def test_multi_turn_context(self, empty_plan):
        """Verify that information is retained across messages."""

        messages = [
            "I want to save ₹100000",
            "I have saved ₹20000",
            "in 8 months",
            "Change my savings target to ₹120000"
        ]

        state = empty_plan

        for message in messages:
            state, reply = process_message(
                state,
                message
            )

            assert isinstance(reply, str)
            assert reply.strip()

        summary = state.summary()

        assert state.target == Decimal("120000")
        assert state.current == Decimal("20000")
        assert state.months == 8

        assert summary["monthly"] == Decimal("12500")
        assert summary["progress"] == pytest.approx(
            Decimal("100") / Decimal("6"),
            abs=Decimal("0.0001")
        )


    def test_ambiguous_message_does_not_modify(
        self,
        base_plan
    ):
        """Ambiguous messages must preserve the existing plan."""

        state, _ = process_message(
            base_plan,
            "Make it 50000"
        )

        assert state == base_plan