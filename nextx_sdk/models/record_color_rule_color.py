from typing import Literal

RecordColorRuleColor = Literal['accent', 'danger', 'info', 'neutral', 'success', 'warning']

RECORD_COLOR_RULE_COLOR_VALUES: set[RecordColorRuleColor] = { 'accent', 'danger', 'info', 'neutral', 'success', 'warning',  }

def check_record_color_rule_color(value: str) -> RecordColorRuleColor:
    if value in RECORD_COLOR_RULE_COLOR_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RECORD_COLOR_RULE_COLOR_VALUES!r}")
