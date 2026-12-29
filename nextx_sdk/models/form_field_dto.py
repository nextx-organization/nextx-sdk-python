from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.crm_field_map_dto import CrmFieldMapDto
  from ..models.form_field_option_dto import FormFieldOptionDto





T = TypeVar("T", bound="FormFieldDto")



@_attrs_define
class FormFieldDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    field_order: int | Unset = UNSET
    """ Thứ tự trường """
    field_type: None | str | Unset = UNSET
    """ Kiểu trường """
    label: None | str | Unset = UNSET
    """ Nhãn hiển thị """
    placeholder: None | str | Unset = UNSET
    """ Chữ gợi ý trong ô """
    is_required: bool | Unset = UNSET
    """ Bắt buộc """
    options: list[FormFieldOptionDto] | None | Unset = UNSET
    """ Các lựa chọn """
    crm_field_map: CrmFieldMapDto | Unset = UNSET
    url_param: None | str | Unset = UNSET
    """ Tham số URL điền sẵn """
    field_key: None | str | Unset = UNSET
    """ Mã trường """





    def to_dict(self) -> dict[str, Any]:
        from ..models.crm_field_map_dto import CrmFieldMapDto # noqa: PLC0415
        from ..models.form_field_option_dto import FormFieldOptionDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        field_order = self.field_order

        field_type: None | str | Unset
        if isinstance(self.field_type, Unset):
            field_type = UNSET
        else:
            field_type = self.field_type

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        placeholder: None | str | Unset
        if isinstance(self.placeholder, Unset):
            placeholder = UNSET
        else:
            placeholder = self.placeholder

        is_required = self.is_required

        options: list[dict[str, Any]] | None | Unset
        if isinstance(self.options, Unset):
            options = UNSET
        elif isinstance(self.options, list):
            options = []
            for options_type_0_item_data in self.options:
                options_type_0_item = options_type_0_item_data.to_dict()
                options.append(options_type_0_item)


        else:
            options = self.options

        crm_field_map: dict[str, Any] | Unset = UNSET
        if not isinstance(self.crm_field_map, Unset):
            crm_field_map = self.crm_field_map.to_dict()

        url_param: None | str | Unset
        if isinstance(self.url_param, Unset):
            url_param = UNSET
        else:
            url_param = self.url_param

        field_key: None | str | Unset
        if isinstance(self.field_key, Unset):
            field_key = UNSET
        else:
            field_key = self.field_key


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if field_order is not UNSET:
            field_dict["fieldOrder"] = field_order
        if field_type is not UNSET:
            field_dict["fieldType"] = field_type
        if label is not UNSET:
            field_dict["label"] = label
        if placeholder is not UNSET:
            field_dict["placeholder"] = placeholder
        if is_required is not UNSET:
            field_dict["isRequired"] = is_required
        if options is not UNSET:
            field_dict["options"] = options
        if crm_field_map is not UNSET:
            field_dict["crmFieldMap"] = crm_field_map
        if url_param is not UNSET:
            field_dict["urlParam"] = url_param
        if field_key is not UNSET:
            field_dict["fieldKey"] = field_key

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.crm_field_map_dto import CrmFieldMapDto # noqa: PLC0415
        from ..models.form_field_option_dto import FormFieldOptionDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        field_order = d.pop("fieldOrder", UNSET)

        def _parse_field_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        field_type = _parse_field_type(d.pop("fieldType", UNSET))


        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))


        def _parse_placeholder(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        placeholder = _parse_placeholder(d.pop("placeholder", UNSET))


        is_required = d.pop("isRequired", UNSET)

        def _parse_options(data: object) -> list[FormFieldOptionDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                options_type_0 = []
                _options_type_0 = data
                for options_type_0_item_data in (_options_type_0):
                    options_type_0_item = FormFieldOptionDto.from_dict(options_type_0_item_data)



                    options_type_0.append(options_type_0_item)

                return options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[FormFieldOptionDto] | None | Unset, data)

        options = _parse_options(d.pop("options", UNSET))


        _crm_field_map = d.pop("crmFieldMap", UNSET)
        crm_field_map: CrmFieldMapDto | Unset
        if isinstance(_crm_field_map,  Unset):
            crm_field_map = UNSET
        else:
            crm_field_map = CrmFieldMapDto.from_dict(_crm_field_map)




        def _parse_url_param(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url_param = _parse_url_param(d.pop("urlParam", UNSET))


        def _parse_field_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        field_key = _parse_field_key(d.pop("fieldKey", UNSET))


        form_field_dto = cls(
            id=id,
            field_order=field_order,
            field_type=field_type,
            label=label,
            placeholder=placeholder,
            is_required=is_required,
            options=options,
            crm_field_map=crm_field_map,
            url_param=url_param,
            field_key=field_key,
        )

        return form_field_dto

