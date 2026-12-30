from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="CampaignProgressDto")



@_attrs_define
class CampaignProgressDto:
    

    total_contacts: int | Unset = UNSET
    """ Tổng số khách """
    called_contacts: int | Unset = UNSET
    """ Số khách đã gọi """
    completed_contacts: int | Unset = UNSET
    """ Số khách đã hoàn tất """
    pending_contacts: int | Unset = UNSET
    """ Số khách đang chờ gọi """
    failed_contacts: int | Unset = UNSET
    """ Số khách gọi lỗi """
    no_answer_contacts: int | Unset = UNSET
    """ Số khách không nghe máy """
    progress_percent: float | Unset = UNSET
    """ Tiến độ, % """





    def to_dict(self) -> dict[str, Any]:
        total_contacts = self.total_contacts

        called_contacts = self.called_contacts

        completed_contacts = self.completed_contacts

        pending_contacts = self.pending_contacts

        failed_contacts = self.failed_contacts

        no_answer_contacts = self.no_answer_contacts

        progress_percent = self.progress_percent


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total_contacts is not UNSET:
            field_dict["totalContacts"] = total_contacts
        if called_contacts is not UNSET:
            field_dict["calledContacts"] = called_contacts
        if completed_contacts is not UNSET:
            field_dict["completedContacts"] = completed_contacts
        if pending_contacts is not UNSET:
            field_dict["pendingContacts"] = pending_contacts
        if failed_contacts is not UNSET:
            field_dict["failedContacts"] = failed_contacts
        if no_answer_contacts is not UNSET:
            field_dict["noAnswerContacts"] = no_answer_contacts
        if progress_percent is not UNSET:
            field_dict["progressPercent"] = progress_percent

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total_contacts = d.pop("totalContacts", UNSET)

        called_contacts = d.pop("calledContacts", UNSET)

        completed_contacts = d.pop("completedContacts", UNSET)

        pending_contacts = d.pop("pendingContacts", UNSET)

        failed_contacts = d.pop("failedContacts", UNSET)

        no_answer_contacts = d.pop("noAnswerContacts", UNSET)

        progress_percent = d.pop("progressPercent", UNSET)

        campaign_progress_dto = cls(
            total_contacts=total_contacts,
            called_contacts=called_contacts,
            completed_contacts=completed_contacts,
            pending_contacts=pending_contacts,
            failed_contacts=failed_contacts,
            no_answer_contacts=no_answer_contacts,
            progress_percent=progress_percent,
        )

        return campaign_progress_dto

