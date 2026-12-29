from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.send_contract_request_internal_type_sign_id import check_send_contract_request_internal_type_sign_id
from ..models.send_contract_request_internal_type_sign_id import SendContractRequestInternalTypeSignId
from ..models.send_contract_request_sign_order_mode import check_send_contract_request_sign_order_mode
from ..models.send_contract_request_sign_order_mode import SendContractRequestSignOrderMode
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.signer_sign_type_dto import SignerSignTypeDto





T = TypeVar("T", bound="SendContractRequest")



@_attrs_define
class SendContractRequest:
    

    sign_types: list[SignerSignTypeDto] | None | Unset = UNSET
    """ Hình thức ký của từng người """
    internal_type_sign_id: SendContractRequestInternalTypeSignId | Unset = UNSET
    """ Hình thức ký của bên mình """
    sign_order_mode: SendContractRequestSignOrderMode | Unset = UNSET
    """ Thứ tự ký; mặc định `SEQUENTIAL` lần lượt từng người """





    def to_dict(self) -> dict[str, Any]:
        from ..models.signer_sign_type_dto import SignerSignTypeDto # noqa: PLC0415
        sign_types: list[dict[str, Any]] | None | Unset
        if isinstance(self.sign_types, Unset):
            sign_types = UNSET
        elif isinstance(self.sign_types, list):
            sign_types = []
            for sign_types_type_0_item_data in self.sign_types:
                sign_types_type_0_item = sign_types_type_0_item_data.to_dict()
                sign_types.append(sign_types_type_0_item)


        else:
            sign_types = self.sign_types

        internal_type_sign_id: int | Unset = UNSET
        if not isinstance(self.internal_type_sign_id, Unset):
            internal_type_sign_id = self.internal_type_sign_id


        sign_order_mode: str | Unset = UNSET
        if not isinstance(self.sign_order_mode, Unset):
            sign_order_mode = self.sign_order_mode



        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if sign_types is not UNSET:
            field_dict["signTypes"] = sign_types
        if internal_type_sign_id is not UNSET:
            field_dict["internalTypeSignId"] = internal_type_sign_id
        if sign_order_mode is not UNSET:
            field_dict["signOrderMode"] = sign_order_mode

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.signer_sign_type_dto import SignerSignTypeDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_sign_types(data: object) -> list[SignerSignTypeDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sign_types_type_0 = []
                _sign_types_type_0 = data
                for sign_types_type_0_item_data in (_sign_types_type_0):
                    sign_types_type_0_item = SignerSignTypeDto.from_dict(sign_types_type_0_item_data)



                    sign_types_type_0.append(sign_types_type_0_item)

                return sign_types_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SignerSignTypeDto] | None | Unset, data)

        sign_types = _parse_sign_types(d.pop("signTypes", UNSET))


        _internal_type_sign_id = d.pop("internalTypeSignId", UNSET)
        internal_type_sign_id: SendContractRequestInternalTypeSignId | Unset
        if isinstance(_internal_type_sign_id,  Unset):
            internal_type_sign_id = UNSET
        else:
            internal_type_sign_id = check_send_contract_request_internal_type_sign_id(_internal_type_sign_id)




        _sign_order_mode = d.pop("signOrderMode", UNSET)
        sign_order_mode: SendContractRequestSignOrderMode | Unset
        if isinstance(_sign_order_mode,  Unset):
            sign_order_mode = UNSET
        else:
            sign_order_mode = check_send_contract_request_sign_order_mode(_sign_order_mode)




        send_contract_request = cls(
            sign_types=sign_types,
            internal_type_sign_id=internal_type_sign_id,
            sign_order_mode=sign_order_mode,
        )

        return send_contract_request

