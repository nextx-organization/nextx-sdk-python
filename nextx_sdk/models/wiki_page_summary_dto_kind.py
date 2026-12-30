from typing import Literal

WikiPageSummaryDtoKind = Literal['Doc', 'Sheet']

WIKI_PAGE_SUMMARY_DTO_KIND_VALUES: set[WikiPageSummaryDtoKind] = { 'Doc', 'Sheet',  }

def check_wiki_page_summary_dto_kind(value: str) -> WikiPageSummaryDtoKind:
    if value in WIKI_PAGE_SUMMARY_DTO_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WIKI_PAGE_SUMMARY_DTO_KIND_VALUES!r}")
