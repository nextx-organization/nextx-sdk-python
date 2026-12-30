from typing import Literal

PipelinesListKind = Literal['All', 'Sales', 'SalesProcess']

PIPELINES_LIST_KIND_VALUES: set[PipelinesListKind] = { 'All', 'Sales', 'SalesProcess',  }

def check_pipelines_list_kind(value: str) -> PipelinesListKind:
    if value in PIPELINES_LIST_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PIPELINES_LIST_KIND_VALUES!r}")
