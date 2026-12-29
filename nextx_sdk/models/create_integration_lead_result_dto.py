from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="CreateIntegrationLeadResultDto")



@_attrs_define
class CreateIntegrationLeadResultDto:
    

    contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    code: None | str | Unset = UNSET
    """ Mã """
    is_new: bool | Unset = UNSET
    """ Vừa được tạo mới """
    matched_by: None | str | Unset = UNSET
    """ Khớp với khách cũ theo tiêu chí nào """
    assignee_id: None | Unset | UUID = UNSET
    """ Id người được giao """
    owner_ignored: bool | Unset = UNSET
    """ Người phụ trách gửi lên không được dùng """
    intake_event_id: None | Unset | UUID = UNSET
    """ Id lượt nhận khách """
    referral_match: None | str | Unset = UNSET
    """ Kết quả khớp mã giới thiệu """





    def to_dict(self) -> dict[str, Any]:
        contact_id: str | Unset = UNSET
        if not isinstance(self.contact_id, Unset):
            contact_id = str(self.contact_id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        is_new = self.is_new

        matched_by: None | str | Unset
        if isinstance(self.matched_by, Unset):
            matched_by = UNSET
        else:
            matched_by = self.matched_by

        assignee_id: None | str | Unset
        if isinstance(self.assignee_id, Unset):
            assignee_id = UNSET
        elif isinstance(self.assignee_id, UUID):
            assignee_id = str(self.assignee_id)
        else:
            assignee_id = self.assignee_id

        owner_ignored = self.owner_ignored

        intake_event_id: None | str | Unset
        if isinstance(self.intake_event_id, Unset):
            intake_event_id = UNSET
        elif isinstance(self.intake_event_id, UUID):
            intake_event_id = str(self.intake_event_id)
        else:
            intake_event_id = self.intake_event_id

        referral_match: None | str | Unset
        if isinstance(self.referral_match, Unset):
            referral_match = UNSET
        else:
            referral_match = self.referral_match


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if code is not UNSET:
            field_dict["code"] = code
        if is_new is not UNSET:
            field_dict["isNew"] = is_new
        if matched_by is not UNSET:
            field_dict["matchedBy"] = matched_by
        if assignee_id is not UNSET:
            field_dict["assigneeId"] = assignee_id
        if owner_ignored is not UNSET:
            field_dict["ownerIgnored"] = owner_ignored
        if intake_event_id is not UNSET:
            field_dict["intakeEventId"] = intake_event_id
        if referral_match is not UNSET:
            field_dict["referralMatch"] = referral_match

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _contact_id = d.pop("contactId", UNSET)
        contact_id: UUID | Unset
        if isinstance(_contact_id,  Unset):
            contact_id = UNSET
        else:
            contact_id = UUID(_contact_id)




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        is_new = d.pop("isNew", UNSET)

        def _parse_matched_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        matched_by = _parse_matched_by(d.pop("matchedBy", UNSET))


        def _parse_assignee_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assignee_id_type_0 = UUID(data)



                return assignee_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        assignee_id = _parse_assignee_id(d.pop("assigneeId", UNSET))


        owner_ignored = d.pop("ownerIgnored", UNSET)

        def _parse_intake_event_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                intake_event_id_type_0 = UUID(data)



                return intake_event_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        intake_event_id = _parse_intake_event_id(d.pop("intakeEventId", UNSET))


        def _parse_referral_match(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        referral_match = _parse_referral_match(d.pop("referralMatch", UNSET))


        create_integration_lead_result_dto = cls(
            contact_id=contact_id,
            code=code,
            is_new=is_new,
            matched_by=matched_by,
            assignee_id=assignee_id,
            owner_ignored=owner_ignored,
            intake_event_id=intake_event_id,
            referral_match=referral_match,
        )

        return create_integration_lead_result_dto

