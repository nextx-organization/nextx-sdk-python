from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.effective_sla_preview_dto import EffectiveSlaPreviewDto
  from ..models.sla_policy_dto import SlaPolicyDto





T = TypeVar("T", bound="SlaPolicyListDto")



@_attrs_define
class SlaPolicyListDto:
    

    policies: list[SlaPolicyDto] | None | Unset = UNSET
    effective: list[EffectiveSlaPreviewDto] | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.effective_sla_preview_dto import EffectiveSlaPreviewDto # noqa: PLC0415
        from ..models.sla_policy_dto import SlaPolicyDto # noqa: PLC0415
        policies: list[dict[str, Any]] | None | Unset
        if isinstance(self.policies, Unset):
            policies = UNSET
        elif isinstance(self.policies, list):
            policies = []
            for policies_type_0_item_data in self.policies:
                policies_type_0_item = policies_type_0_item_data.to_dict()
                policies.append(policies_type_0_item)


        else:
            policies = self.policies

        effective: list[dict[str, Any]] | None | Unset
        if isinstance(self.effective, Unset):
            effective = UNSET
        elif isinstance(self.effective, list):
            effective = []
            for effective_type_0_item_data in self.effective:
                effective_type_0_item = effective_type_0_item_data.to_dict()
                effective.append(effective_type_0_item)


        else:
            effective = self.effective


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if policies is not UNSET:
            field_dict["policies"] = policies
        if effective is not UNSET:
            field_dict["effective"] = effective

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.effective_sla_preview_dto import EffectiveSlaPreviewDto # noqa: PLC0415
        from ..models.sla_policy_dto import SlaPolicyDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_policies(data: object) -> list[SlaPolicyDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                policies_type_0 = []
                _policies_type_0 = data
                for policies_type_0_item_data in (_policies_type_0):
                    policies_type_0_item = SlaPolicyDto.from_dict(policies_type_0_item_data)



                    policies_type_0.append(policies_type_0_item)

                return policies_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SlaPolicyDto] | None | Unset, data)

        policies = _parse_policies(d.pop("policies", UNSET))


        def _parse_effective(data: object) -> list[EffectiveSlaPreviewDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                effective_type_0 = []
                _effective_type_0 = data
                for effective_type_0_item_data in (_effective_type_0):
                    effective_type_0_item = EffectiveSlaPreviewDto.from_dict(effective_type_0_item_data)



                    effective_type_0.append(effective_type_0_item)

                return effective_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[EffectiveSlaPreviewDto] | None | Unset, data)

        effective = _parse_effective(d.pop("effective", UNSET))


        sla_policy_list_dto = cls(
            policies=policies,
            effective=effective,
        )

        return sla_policy_list_dto

