# Group4_ConvAI_Assignment_1_AK_Savings_Goal_Planner
A Python-based Conversational AI Savings Goal Planner that helps users achieve financial savings targets. It calculates required monthly contributions based on target amount, current savings, and deadline, supports real-time recalculation when inputs change, tracks savings progress, and provides an interactive chat interface using Streamlit.

# Unit Test Execution Report
## 1. Test Execution Summary

The Savings Goal Planner application was successfully validated using
the **Pytest framework** in the Virtual Lab environment.

The automated unit tests verify savings goal calculations, input
validation, boundary conditions, missing information handling,
and multi-turn conversation management.

### Test Environment

| Parameter | Details |
|-----------|---------|
| Execution Environment | Virtual Lab |
| Operating System | Linux |
| Python Version | 3.12.7 |
| Testing Framework | Pytest 9.2.0 |
| Pluggy Version | 1.7.0 |
| AnyIO Version | 4.6.2 |
| Python Executable | `/home/cloud/anaconda3/bin/python` |
| Test Module | `test_core.py` |
| Execution Command | `python -m pytest test_core.py -v` |
| Total Test Cases | 15 |
| Passed | 15 |
| Failed | 0 |
| Pass Percentage | **100%** |
| Execution Time | **0.04 seconds** |
| Overall Status | **PASSED** |

---

## 2. Detailed Test Results

| TC ID | Test Category | Test Scenario | Result |
|-------|---------------|---------------|--------|
| TC_01 | Savings Goal Calculations | Create savings goal | ✅ PASSED |
| TC_02 | Savings Goal Calculations | Update target amount | ✅ PASSED |
| TC_03 | Savings Goal Calculations | Update current savings | ✅ PASSED |
| TC_04 | Savings Goal Calculations | Update savings timeline | ✅ PASSED |
| TC_05 | Missing Information | Missing current savings and timeline | ✅ PASSED |
| TC_06 | Invalid Inputs | Negative target amount | ✅ PASSED |
| TC_07 | Invalid Inputs | Negative timeline | ✅ PASSED |
| TC_08 | Invalid Inputs | Fractional timeline | ✅ PASSED |
| TC_09 | Invalid Inputs | Zero months rejected | ✅ PASSED |
| TC_10 | Boundary Conditions | Goal achieved without timeline | ✅ PASSED |
| TC_11 | Boundary Conditions | Savings exceed target | ✅ PASSED |
| TC_12 | Boundary Conditions | Zero current savings | ✅ PASSED |
| TC_13 | Boundary Conditions | Minimum valid timeline | ✅ PASSED |
| TC_14 | Conversation Handling | Multi-turn conversation context | ✅ PASSED |
| TC_15 | Conversation Handling | Ambiguous message does not modify state | ✅ PASSED |

---

## 3. Test Results by Category

| Test Category | Total Tests | Passed | Failed | Status |
|---------------|-------------|--------|--------|--------|
| Savings Goal Calculations | 4 | 4 | 0 | ✅ PASS |
| Missing Information | 1 | 1 | 0 | ✅ PASS |
| Invalid Inputs | 4 | 4 | 0 | ✅ PASS |
| Boundary Conditions | 4 | 4 | 0 | ✅ PASS |
| Conversation Handling | 2 | 2 | 0 | ✅ PASS |
| **Total** | **15** | **15** | **0** | **100% PASS** |

---

## 4. Pytest Execution Output

### Execution Command

```bash
python -m pytest test_core.py -v
```

### Test Execution Log

```text
========================= test session starts =========================

platform linux -- Python 3.12.7, pytest-9.2.0, pluggy-1.7.0
Python executable: /home/cloud/anaconda3/bin/python

cachedir: .pytest_cache
plugins: anyio-4.6.2

collected 15 items

test_core.py::TestSavingsGoalCalculations::test_main_scenarios[create_savings_goal] PASSED [  6%]
test_core.py::TestSavingsGoalCalculations::test_main_scenarios[update_target_amount] PASSED [ 13%]
test_core.py::TestSavingsGoalCalculations::test_main_scenarios[update_current_savings] PASSED [ 20%]
test_core.py::TestSavingsGoalCalculations::test_main_scenarios[update_savings_timeline] PASSED [ 26%]

test_core.py::TestMissingInformation::test_missing_current_savings_and_timeline PASSED [ 33%]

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

========================= 15 passed in 0.04s =========================
```

---

## 5. Test Execution Analysis

### 5.1 Savings Goal Calculations

**Result: 4/4 PASSED**

The tests successfully verified:

- Creation of a new savings goal.
- Updating the target savings amount.
- Updating the current savings amount.
- Modifying the savings timeline.

### 5.2 Missing Information Handling

**Result: 1/1 PASSED**

The test verified application behavior when the current savings
amount and savings timeline are not provided.

### 5.3 Invalid Input Validation

**Result: 4/4 PASSED**

The tests verified the handling of:

- Negative savings target amounts.
- Negative savings timelines.
- Fractional timeline values.
- Zero-month timelines.

The tests also verified that invalid inputs do not
incorrectly modify the existing application state.

### 5.4 Boundary Conditions

**Result: 4/4 PASSED**

The tests verified:

- Savings goal already achieved without a timeline.
- Current savings exceeding the target amount.
- Zero current savings.
- Minimum valid savings timeline.

### 5.5 Conversation Handling

**Result: 2/2 PASSED**

The tests verified:

- Preservation of context across multiple conversation turns.
- Handling of ambiguous messages without modifying
  the existing savings plan.

---

## 6. Test Execution Conclusion

All **15 automated unit tests passed successfully** in the
BITS Pilani Linux Lab environment.

### Key Results

- **Total Test Cases:** 15
- **Passed Test Cases:** 15
- **Failed Test Cases:** 0
- **Pass Rate:** 100%
- **Execution Time:** 0.04 seconds
- **Execution Environment:** Linux / Python 3.12.7
- **Testing Framework:** Pytest 9.2.0

### Final Test Status

**✅ PASSED - 15/15 Test Cases Successful**

The test execution confirms that the implemented functionality
behaves as expected for all executed test scenarios.

---
