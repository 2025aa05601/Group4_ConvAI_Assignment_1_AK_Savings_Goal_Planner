# Savings Goal Planner - Unit Test Report

## 1. Overview

The Savings Goal Planner was tested using **Pytest** to validate savings-goal creation and updates, calculations, missing information, invalid inputs, boundary conditions, and multi-turn conversation handling.

**Result: PASSED - 15 of 15 tests (100%)**, with no failures reported.

## 2. Test Environment and Execution Summary

| Parameter | Details |
|---|---|
| Operating system | Linux (linux) |
| Python version | 3.12.7 |
| Test framework | Pytest 9.2.0 |
| Pluggy version | 1.6.0 |
| AnyIO version | 4.6.2 |
| Test module | `test_core.py` |
| Tests collected | 15 |
| Passed | 15 |
| Failed | 0 |
| Pass rate | 100% |
| Execution time | 0.04 seconds |
| Overall status | **PASSED** |

## 3. Test Design and Expected Results

### 3.1 Functional Calculation Tests

The standard test fixture uses a target of **₹100,000**, current savings of **₹20,000**, and a timeline of **8 months**. Each update scenario is evaluated against that baseline.

| Test ID | Test objective | Exercised input | Expected target | Expected current savings | Expected months | Expected monthly savings | Expected progress |
|---|---|---|---:|---:|---:|---:|---:|
| TC01 | Create savings goal | Target=100000, Current=20000, Months=8 | ₹100,000 | ₹20,000 | 8 | ₹10,000 | 20% |
| TC02 | Update target amount | Target=120000 | ₹120,000 | ₹20,000 | 8 | ₹12,500 | 16.67% |
| TC03 | Update current savings | Current=40000 | ₹100,000 | ₹40,000 | 8 | ₹7,500 | 40% |
| TC04 | Update savings timeline | Months=10 | ₹100,000 | ₹20,000 | 10 | ₹8,000 | 20% |

### 3.2 Missing Information Test

| Test ID | Test objective | Exercised input | Expected behavior |
|---|---|---|---|
| TC05 | Missing information | Target=150000; Current=None; Months=None | Request current savings and timeline |

### 3.3 Invalid Input Tests

| Test ID | Test objective | Exercised input | Expected behavior |
|---|---|---|---|
| TC06 | Negative target validation | Target=-100 | Reject input and preserve existing plan |
| TC07 | Negative timeline validation | Months=-2 | Reject input and preserve existing plan |
| TC08 | Fractional timeline validation | Months=1.5 | Reject input and preserve existing plan |
| TC09 | Zero timeline validation | Months=0 | Reject input; timeline must be at least 1 month |

### 3.4 Boundary Value Tests

| Test ID | Test objective | Target | Current savings | Months | Expected remaining | Expected monthly savings | Expected progress |
|---|---|---:|---:|---|---:|---:|---:|
| TC10 | Goal already achieved | ₹200,000 | ₹200,000 | None | ₹0 | ₹0 | 100% |
| TC11 | Savings exceed target | ₹100 | ₹150 | 2 → 4 | ₹0 | ₹0 | 100% |
| TC12 | Zero current savings | ₹100,000 | ₹0 | 10 | ₹100,000 | ₹10,000 | 0% |
| TC13 | Minimum valid timeline | ₹10,000 | ₹2,000 | 1 | ₹8,000 | ₹8,000 | 20% |

### 3.5 Conversation Handling Tests

| Test ID | Test objective | Exercised input | Expected result |
|---|---|---|---|
| TC14 | Multi-turn conversation | Target=100000 → Current=20000 → Months=8 → Target=120000 | Target=120000; Current=20000; Months=8; Monthly=12500; Progress=16.67% |
| TC15 | Ambiguous input handling | `Make it 50000` | Preserve existing plan without modification |

## 4. Summary of Exercised Values and Coverage

| Object / parameter | Exercised values | Coverage purpose |
|---|---|---|
| `Plan.target` | -100, 100, 10000, 100000, 120000, 150000, 200000 | Negative, valid, update, boundary |
| `Plan.current` | 0, 150, 2000, 20000, 40000, 200000 | Zero, valid, update, equal/exceed target |
| `Plan.months` | -2, 0, 1, 1.5, 2, 4, 8, 10, None | Invalid, minimum, valid, missing |
| `summary()["remaining"]` | 0, 8000, 100000 | Goal achieved, normal calculation |
| `summary()["monthly"]` | 0, 7500, 8000, 10000, 12500 | Goal achieved, normal calculation |
| `summary()["progress"]` | 0%, 16.67%, 20%, 40%, 100% | No progress, partial progress, completed |
| `process_message()` | Valid, invalid, incomplete, ambiguous, multi-turn | Conversational input handling |
| Plan state | Initial, updated, incomplete, preserved | State management |

> **Scope note:** These values summarize the supplied test-design coverage. They are not an exhaustive list of all supported inputs or all values asserted by the application.

## 5. Detailed Test Execution Results

| Test ID | Category | Scenario | Result |
|---|---|---|---|
| TC01 | Savings goal calculations | Create savings goal | **PASSED** |
| TC02 | Savings goal calculations | Update target amount | **PASSED** |
| TC03 | Savings goal calculations | Update current savings | **PASSED** |
| TC04 | Savings goal calculations | Update savings timeline | **PASSED** |
| TC05 | Missing information | Missing current savings and timeline | **PASSED** |
| TC06 | Invalid inputs | Negative target amount | **PASSED** |
| TC07 | Invalid inputs | Negative timeline | **PASSED** |
| TC08 | Invalid inputs | Fractional timeline | **PASSED** |
| TC09 | Invalid inputs | Zero months rejected | **PASSED** |
| TC10 | Boundary conditions | Goal achieved without timeline | **PASSED** |
| TC11 | Boundary conditions | Savings exceed target | **PASSED** |
| TC12 | Boundary conditions | Zero current savings | **PASSED** |
| TC13 | Boundary conditions | Minimum valid timeline | **PASSED** |
| TC14 | Conversation handling | Multi-turn conversation context | **PASSED** |
| TC15 | Conversation handling | Ambiguous message does not modify state | **PASSED** |

## 6. Results by Category

| Test category | Total | Passed | Failed | Status |
|---|---:|---:|---:|---|
| Savings goal calculations | 4 | 4 | 0 | PASS |
| Missing information | 1 | 1 | 0 | PASS |
| Invalid inputs | 4 | 4 | 0 | PASS |
| Boundary conditions | 4 | 4 | 0 | PASS |
| Conversation handling | 2 | 2 | 0 | PASS |
| **Total** | **15** | **15** | **0** | **100% PASS** |

## 7. Pytest Execution Evidence

The following output is transcribed from the supplied Linux terminal screenshot. The test command was `python -m pytest test_core.py -v`.

```text
(base) [s2025aa05601@ip-10-3-24-122 Group4_ConvAI_Assignment_1_AK_Savings_Goal_Planner-main]$ python -m pytest test_core.py -v
============================= test session starts =============================
platform linux -- Python 3.12.7, pytest-9.2.0, pluggy-1.7.0
cachedir: .pytest_cache
rootdir: /home/s2025aa05601/Downloads/Group4_ConvAI_Assignment_1_AK_Savings_Goal_Planner-main
plugins: anyio-4.6.2
collected 15 items

test_core.py::TestSavingsGoalCalculations::test_main_scenarios[create_savings_goal] PASSED [  6%]
test_core.py::TestSavingsGoalCalculations::test_main_scenarios[update_target_amount] PASSED [ 13%]
test_core.py::TestSavingsGoalCalculations::test_main_scenarios[update_current_savings] PASSED [ 20%]
test_core.py::TestSavingsGoalCalculations::test_main_scenarios[update_savings_timeline] PASSED [ 26%]
test_core.py::TestInvalidInputs::test_invalid_inputs_preserve_state[missing_fields] PASSED [ 33%]
test_core.py::TestInvalidInputs::test_invalid_inputs_preserve_state[negative_target] PASSED [ 40%]
test_core.py::TestInvalidInputs::test_invalid_inputs_preserve_state[negative_timeline] PASSED [ 46%]
test_core.py::TestInvalidInputs::test_invalid_inputs_preserve_state[fractional_timeline] PASSED [ 53%]
test_core.py::TestInvalidInputs::test_zero_months_rejected PASSED [ 60%]
test_core.py::TestBoundaryConditions::test_goal_achieved_without_timeline PASSED [ 66%]
test_core.py::TestBoundaryConditions::test_savings_exceed_target PASSED [ 73%]
test_core.py::TestBoundaryConditions::test_zero_current_savings PASSED [ 80%]
test_core.py::TestBoundaryConditions::test_minimum_valid_timeline PASSED [ 86%]
test_core.py::TestConversationHandling::test_multi_turn_context PASSED [ 93%]
test_core.py::TestConversationHandling::test_ambiguous_message_does_not_modify PASSED [100%]

============================== 15 passed in 0.04s ==============================
```

**Evidence summary:** All 15 tests passed in 0.04 seconds. The screenshot identifies the missing-fields case as a parameterized `TestInvalidInputs` test, rather than a separate `TestMissingInformation` class. The coverage grouping in this report remains organized by functional scenario.

## 8. Conclusion

All **15 automated unit tests passed**, giving a **100% pass rate** in the supplied Pytest execution. The test suite verifies savings calculations and updates, prompts for missing information, rejection of invalid inputs, boundary handling, multi-turn context, and preservation of plan state when input is invalid or ambiguous.

**Final test status: PASSED (15/15).** No test failures were reported.

*This report consolidates the test design and execution results supplied for submission; it does not represent an independent rerun of the test suite.*
