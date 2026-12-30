from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateCandidateRequest")



@_attrs_define
class UpdateCandidateRequest:
    

    full_name: None | str
    """ Họ và tên """
    source: None | str
    """ Nguồn: `Referral`, `JobBoard`, `Social`, `Agency`, `Direct` hoặc `Other`. Giá trị khác được lưu là `Other`
    """
    email: None | str | Unset = UNSET
    """ Địa chỉ email """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    resume_url: None | str | Unset = UNSET
    """ Đường dẫn hồ sơ xin việc """
    linked_in: None | str | Unset = UNSET
    """ Đường dẫn LinkedIn """
    source_detail: None | str | Unset = UNSET
    """ Ghi rõ nguồn ứng viên """
    tags_json: None | str | Unset = UNSET
    """ Nhãn, dạng chuỗi JSON """
    notes: None | str | Unset = UNSET
    """ Ghi chú """





    def to_dict(self) -> dict[str, Any]:
        full_name: None | str
        full_name = self.full_name

        source: None | str
        source = self.source

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        resume_url: None | str | Unset
        if isinstance(self.resume_url, Unset):
            resume_url = UNSET
        else:
            resume_url = self.resume_url

        linked_in: None | str | Unset
        if isinstance(self.linked_in, Unset):
            linked_in = UNSET
        else:
            linked_in = self.linked_in

        source_detail: None | str | Unset
        if isinstance(self.source_detail, Unset):
            source_detail = UNSET
        else:
            source_detail = self.source_detail

        tags_json: None | str | Unset
        if isinstance(self.tags_json, Unset):
            tags_json = UNSET
        else:
            tags_json = self.tags_json

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "fullName": full_name,
            "source": source,
        })
        if email is not UNSET:
            field_dict["email"] = email
        if phone is not UNSET:
            field_dict["phone"] = phone
        if resume_url is not UNSET:
            field_dict["resumeUrl"] = resume_url
        if linked_in is not UNSET:
            field_dict["linkedIn"] = linked_in
        if source_detail is not UNSET:
            field_dict["sourceDetail"] = source_detail
        if tags_json is not UNSET:
            field_dict["tagsJson"] = tags_json
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_full_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        full_name = _parse_full_name(d.pop("fullName"))


        def _parse_source(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source = _parse_source(d.pop("source"))


        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))


        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("phone", UNSET))


        def _parse_resume_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        resume_url = _parse_resume_url(d.pop("resumeUrl", UNSET))


        def _parse_linked_in(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        linked_in = _parse_linked_in(d.pop("linkedIn", UNSET))


        def _parse_source_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_detail = _parse_source_detail(d.pop("sourceDetail", UNSET))


        def _parse_tags_json(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tags_json = _parse_tags_json(d.pop("tagsJson", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        update_candidate_request = cls(
            full_name=full_name,
            source=source,
            email=email,
            phone=phone,
            resume_url=resume_url,
            linked_in=linked_in,
            source_detail=source_detail,
            tags_json=tags_json,
            notes=notes,
        )

        return update_candidate_request

