from typing import Literal

RecruitmentCandidatesListSource = Literal['AGENCY', 'DIRECT', 'JOB_BOARD', 'OTHER', 'REFERRAL', 'SOCIAL']

RECRUITMENT_CANDIDATES_LIST_SOURCE_VALUES: set[RecruitmentCandidatesListSource] = { 'AGENCY', 'DIRECT', 'JOB_BOARD', 'OTHER', 'REFERRAL', 'SOCIAL',  }

def check_recruitment_candidates_list_source(value: str) -> RecruitmentCandidatesListSource:
    if value in RECRUITMENT_CANDIDATES_LIST_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RECRUITMENT_CANDIDATES_LIST_SOURCE_VALUES!r}")
