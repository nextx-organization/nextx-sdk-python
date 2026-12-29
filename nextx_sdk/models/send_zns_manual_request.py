from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.send_zns_manual_request_params_type_0 import SendZnsManualRequestParamsType0





T = TypeVar("T", bound="SendZnsManualRequest")



@_attrs_define
class SendZnsManualRequest:
    

    phone: None | str
    """ Số điện thoại """
    template_id: None | str
    """ Id mẫu """
    params: None | SendZnsManualRequestParamsType0 | Unset = UNSET
    """ Giá trị các tham số của mẫu tin """





    def to_dict(self) -> dict[str, Any]:
        from ..models.send_zns_manual_request_params_type_0 import SendZnsManualRequestParamsType0 # noqa: PLC0415
        phone: None | str
        phone = self.phone

        template_id: None | str
        template_id = self.template_id

        params: dict[str, Any] | None | Unset
        if isinstance(self.params, Unset):
            params = UNSET
        elif isinstance(self.params, SendZnsManualRequestParamsType0):
            params = self.params.to_dict()
        else:
            params = self.params


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "phone": phone,
            "templateId": template_id,
        })
        if params is not UNSET:
            field_dict["params"] = params

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.send_zns_manual_request_params_type_0 import SendZnsManualRequestParamsType0 # noqa: PLC0415
        d = dict(src_dict)
        def _parse_phone(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        phone = _parse_phone(d.pop("phone"))


        def _parse_template_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        template_id = _parse_template_id(d.pop("templateId"))


        def _parse_params(data: object) -> None | SendZnsManualRequestParamsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                params_type_0 = SendZnsManualRequestParamsType0.from_dict(data)



                return params_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SendZnsManualRequestParamsType0 | Unset, data)

        params = _parse_params(d.pop("params", UNSET))


        send_zns_manual_request = cls(
            phone=phone,
            template_id=template_id,
            params=params,
        )

        return send_zns_manual_request

