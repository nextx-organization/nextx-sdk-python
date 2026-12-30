from typing import Literal

SamplingRuleMode = Literal['LOT_SIZE', 'PER_BATCH', 'PER_LOT']

SAMPLING_RULE_MODE_VALUES: set[SamplingRuleMode] = { 'LOT_SIZE', 'PER_BATCH', 'PER_LOT',  }

def check_sampling_rule_mode(value: str) -> SamplingRuleMode:
    if value in SAMPLING_RULE_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SAMPLING_RULE_MODE_VALUES!r}")
