from typing import Literal

WikiPageDtoKind = Literal['Doc', 'Sheet']

WIKI_PAGE_DTO_KIND_VALUES: set[WikiPageDtoKind] = { 'Doc', 'Sheet',  }

def check_wiki_page_dto_kind(value: str) -> WikiPageDtoKind:
    if value in WIKI_PAGE_DTO_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WIKI_PAGE_DTO_KIND_VALUES!r}")
