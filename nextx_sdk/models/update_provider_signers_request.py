from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.provider_signer_dto import ProviderSignerDto





T = TypeVar("T", bound="UpdateProviderSignersRequest")



@_attrs_define
class UpdateProviderSignersRequest:
    

    signers: list[ProviderSignerDto] | None
    """ Những người ký """





    def to_dict(self) -> dict[str, Any]:
        from ..models.provider_signer_dto import ProviderSignerDto # noqa: PLC0415
        signers: list[dict[str, Any]] | None
        if isinstance(self.signers, list):
            signers = []
            for signers_type_0_item_data in self.signers:
                signers_type_0_item = signers_type_0_item_data.to_dict()
                signers.append(signers_type_0_item)


        else:
            signers = self.signers


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "signers": signers,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.provider_signer_dto import ProviderSignerDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_signers(data: object) -> list[ProviderSignerDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                signers_type_0 = []
                _signers_type_0 = data
                for signers_type_0_item_data in (_signers_type_0):
                    signers_type_0_item = ProviderSignerDto.from_dict(signers_type_0_item_data)



                    signers_type_0.append(signers_type_0_item)

                return signers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ProviderSignerDto] | None, data)

        signers = _parse_signers(d.pop("signers"))


        update_provider_signers_request = cls(
            signers=signers,
        )

        return update_provider_signers_request

