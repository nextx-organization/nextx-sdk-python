from typing import Literal

MealPlanSummaryDtoStatus = Literal['ACTIVE', 'DRAFT', 'FINISHED', 'PENDING', 'REJECTED']

MEAL_PLAN_SUMMARY_DTO_STATUS_VALUES: set[MealPlanSummaryDtoStatus] = { 'ACTIVE', 'DRAFT', 'FINISHED', 'PENDING', 'REJECTED',  }

def check_meal_plan_summary_dto_status(value: str) -> MealPlanSummaryDtoStatus:
    if value in MEAL_PLAN_SUMMARY_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MEAL_PLAN_SUMMARY_DTO_STATUS_VALUES!r}")
