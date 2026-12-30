from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.candidate_application_summary_dto import CandidateApplicationSummaryDto





T = TypeVar("T", bound="CandidateDetailDto")



@_attrs_define
class CandidateDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    full_name: None | str | Unset = UNSET
    """ Họ và tên """
    email: None | str | Unset = UNSET
    """ Địa chỉ email """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    resume_url: None | str | Unset = UNSET
    """ Đường dẫn hồ sơ xin việc """
    linked_in: None | str | Unset = UNSET
    """ Đường dẫn LinkedIn """
    source: None | str | Unset = UNSET
    """ Nguồn """
    source_detail: None | str | Unset = UNSET
    """ Ghi rõ nguồn ứng viên """
    tags_json: None | str | Unset = UNSET
    """ Nhãn, dạng chuỗi JSON """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    applications: list[CandidateApplicationSummaryDto] | None | Unset = UNSET
    """ Các lần ứng tuyển """





    def to_dict(self) -> dict[str, Any]:
        from ..models.candidate_application_summary_dto import CandidateApplicationSummaryDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        full_name: None | str | Unset
        if isinstance(self.full_name, Unset):
            full_name = UNSET
        else:
            full_name = self.full_name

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

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source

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

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        applications: list[dict[str, Any]] | None | Unset
        if isinstance(self.applications, Unset):
            applications = UNSET
        elif isinstance(self.applications, list):
            applications = []
            for applications_type_0_item_data in self.applications:
                applications_type_0_item = applications_type_0_item_data.to_dict()
                applications.append(applications_type_0_item)


        else:
            applications = self.applications


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if full_name is not UNSET:
            field_dict["fullName"] = full_name
        if email is not UNSET:
            field_dict["email"] = email
        if phone is not UNSET:
            field_dict["phone"] = phone
        if resume_url is not UNSET:
            field_dict["resumeUrl"] = resume_url
        if linked_in is not UNSET:
            field_dict["linkedIn"] = linked_in
        if source is not UNSET:
            field_dict["source"] = source
        if source_detail is not UNSET:
            field_dict["sourceDetail"] = source_detail
        if tags_json is not UNSET:
            field_dict["tagsJson"] = tags_json
        if notes is not UNSET:
            field_dict["notes"] = notes
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if applications is not UNSET:
            field_dict["applications"] = applications

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.candidate_application_summary_dto import CandidateApplicationSummaryDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_full_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        full_name = _parse_full_name(d.pop("fullName", UNSET))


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


        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))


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


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_applications(data: object) -> list[CandidateApplicationSummaryDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                applications_type_0 = []
                _applications_type_0 = data
                for applications_type_0_item_data in (_applications_type_0):
                    applications_type_0_item = CandidateApplicationSummaryDto.from_dict(applications_type_0_item_data)



                    applications_type_0.append(applications_type_0_item)

                return applications_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CandidateApplicationSummaryDto] | None | Unset, data)

        applications = _parse_applications(d.pop("applications", UNSET))


        candidate_detail_dto = cls(
            id=id,
            full_name=full_name,
            email=email,
            phone=phone,
            resume_url=resume_url,
            linked_in=linked_in,
            source=source,
            source_detail=source_detail,
            tags_json=tags_json,
            notes=notes,
            created_at=created_at,
            applications=applications,
        )

        return candidate_detail_dto

