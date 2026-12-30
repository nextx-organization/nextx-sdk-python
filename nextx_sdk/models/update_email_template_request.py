from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateEmailTemplateRequest")



@_attrs_define
class UpdateEmailTemplateRequest:
    

    name: None | str
    """ Tên """
    category: None | str | Unset = UNSET
    """ Nhóm phân loại """
    mjml_content: None | str | Unset = UNSET
    """ Mã nguồn MJML của email """
    html_content: None | str | Unset = UNSET
    """ Nội dung HTML """
    design_json: None | str | Unset = UNSET
    """ Thiết kế email dạng JSON """





    def to_dict(self) -> dict[str, Any]:
        name: None | str
        name = self.name

        category: None | str | Unset
        if isinstance(self.category, Unset):
            category = UNSET
        else:
            category = self.category

        mjml_content: None | str | Unset
        if isinstance(self.mjml_content, Unset):
            mjml_content = UNSET
        else:
            mjml_content = self.mjml_content

        html_content: None | str | Unset
        if isinstance(self.html_content, Unset):
            html_content = UNSET
        else:
            html_content = self.html_content

        design_json: None | str | Unset
        if isinstance(self.design_json, Unset):
            design_json = UNSET
        else:
            design_json = self.design_json


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "name": name,
        })
        if category is not UNSET:
            field_dict["category"] = category
        if mjml_content is not UNSET:
            field_dict["mjmlContent"] = mjml_content
        if html_content is not UNSET:
            field_dict["htmlContent"] = html_content
        if design_json is not UNSET:
            field_dict["designJson"] = design_json

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        def _parse_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category = _parse_category(d.pop("category", UNSET))


        def _parse_mjml_content(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mjml_content = _parse_mjml_content(d.pop("mjmlContent", UNSET))


        def _parse_html_content(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        html_content = _parse_html_content(d.pop("htmlContent", UNSET))


        def _parse_design_json(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        design_json = _parse_design_json(d.pop("designJson", UNSET))


        update_email_template_request = cls(
            name=name,
            category=category,
            mjml_content=mjml_content,
            html_content=html_content,
            design_json=design_json,
        )

        return update_email_template_request

