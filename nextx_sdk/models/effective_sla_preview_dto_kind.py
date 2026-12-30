from typing import Literal

EffectiveSlaPreviewDtoKind = Literal['Comment', 'Message']

EFFECTIVE_SLA_PREVIEW_DTO_KIND_VALUES: set[EffectiveSlaPreviewDtoKind] = { 'Comment', 'Message',  }

def check_effective_sla_preview_dto_kind(value: str) -> EffectiveSlaPreviewDtoKind:
    if value in EFFECTIVE_SLA_PREVIEW_DTO_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {EFFECTIVE_SLA_PREVIEW_DTO_KIND_VALUES!r}")
