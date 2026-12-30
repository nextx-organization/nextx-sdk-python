from typing import Literal

SetLifecycleStageRequestStage = Literal['Customer', 'Evangelist', 'Lead', 'Mql', 'Opportunity', 'Sql', 'Subscriber']

SET_LIFECYCLE_STAGE_REQUEST_STAGE_VALUES: set[SetLifecycleStageRequestStage] = { 'Customer', 'Evangelist', 'Lead', 'Mql', 'Opportunity', 'Sql', 'Subscriber',  }

def check_set_lifecycle_stage_request_stage(value: str) -> SetLifecycleStageRequestStage:
    if value in SET_LIFECYCLE_STAGE_REQUEST_STAGE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SET_LIFECYCLE_STAGE_REQUEST_STAGE_VALUES!r}")
