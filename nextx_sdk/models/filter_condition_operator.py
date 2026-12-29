from typing import Literal

FilterConditionOperator = Literal['contains', 'doesNotContain', 'is', 'isEmpty', 'isGreater', 'isGreaterEqual', 'isLess', 'isLessEqual', 'isNot', 'isNotEmpty']

FILTER_CONDITION_OPERATOR_VALUES: set[FilterConditionOperator] = { 'contains', 'doesNotContain', 'is', 'isEmpty', 'isGreater', 'isGreaterEqual', 'isLess', 'isLessEqual', 'isNot', 'isNotEmpty',  }

def check_filter_condition_operator(value: str) -> FilterConditionOperator:
    if value in FILTER_CONDITION_OPERATOR_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {FILTER_CONDITION_OPERATOR_VALUES!r}")
