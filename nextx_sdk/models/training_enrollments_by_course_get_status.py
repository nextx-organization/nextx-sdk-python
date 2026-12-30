from typing import Literal

TrainingEnrollmentsByCourseGetStatus = Literal['COMPLETED', 'DROPPED', 'ENROLLED', 'IN_PROGRESS']

TRAINING_ENROLLMENTS_BY_COURSE_GET_STATUS_VALUES: set[TrainingEnrollmentsByCourseGetStatus] = { 'COMPLETED', 'DROPPED', 'ENROLLED', 'IN_PROGRESS',  }

def check_training_enrollments_by_course_get_status(value: str) -> TrainingEnrollmentsByCourseGetStatus:
    if value in TRAINING_ENROLLMENTS_BY_COURSE_GET_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRAINING_ENROLLMENTS_BY_COURSE_GET_STATUS_VALUES!r}")
