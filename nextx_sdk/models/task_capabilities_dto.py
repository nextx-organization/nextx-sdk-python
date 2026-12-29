from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="TaskCapabilitiesDto")



@_attrs_define
class TaskCapabilitiesDto:
    

    edit: bool | Unset = UNSET
    """ Bạn được sửa """
    reassign: bool | Unset = UNSET
    """ Bạn được giao lại """
    statuses: list[str] | None | Unset = UNSET
    """ Các trạng thái """
    due: bool | Unset = UNSET
    """ Bạn được đổi hạn """
    priority: bool | Unset = UNSET
    """ Mức ưu tiên """
    delete: bool | Unset = UNSET
    """ Bạn được xoá """
    review: bool | Unset = UNSET
    """ Bạn được duyệt """
    coordinator: bool | Unset = UNSET
    """ Bạn là người điều phối """
    coordinator_folder_ids: list[UUID] | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        edit = self.edit

        reassign = self.reassign

        statuses: list[str] | None | Unset
        if isinstance(self.statuses, Unset):
            statuses = UNSET
        elif isinstance(self.statuses, list):
            statuses = self.statuses


        else:
            statuses = self.statuses

        due = self.due

        priority = self.priority

        delete = self.delete

        review = self.review

        coordinator = self.coordinator

        coordinator_folder_ids: list[str] | None | Unset
        if isinstance(self.coordinator_folder_ids, Unset):
            coordinator_folder_ids = UNSET
        elif isinstance(self.coordinator_folder_ids, list):
            coordinator_folder_ids = []
            for coordinator_folder_ids_type_0_item_data in self.coordinator_folder_ids:
                coordinator_folder_ids_type_0_item = str(coordinator_folder_ids_type_0_item_data)
                coordinator_folder_ids.append(coordinator_folder_ids_type_0_item)


        else:
            coordinator_folder_ids = self.coordinator_folder_ids


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if edit is not UNSET:
            field_dict["edit"] = edit
        if reassign is not UNSET:
            field_dict["reassign"] = reassign
        if statuses is not UNSET:
            field_dict["statuses"] = statuses
        if due is not UNSET:
            field_dict["due"] = due
        if priority is not UNSET:
            field_dict["priority"] = priority
        if delete is not UNSET:
            field_dict["delete"] = delete
        if review is not UNSET:
            field_dict["review"] = review
        if coordinator is not UNSET:
            field_dict["coordinator"] = coordinator
        if coordinator_folder_ids is not UNSET:
            field_dict["coordinatorFolderIds"] = coordinator_folder_ids

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        edit = d.pop("edit", UNSET)

        reassign = d.pop("reassign", UNSET)

        def _parse_statuses(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                statuses_type_0 = cast(list[str], data)

                return statuses_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        statuses = _parse_statuses(d.pop("statuses", UNSET))


        due = d.pop("due", UNSET)

        priority = d.pop("priority", UNSET)

        delete = d.pop("delete", UNSET)

        review = d.pop("review", UNSET)

        coordinator = d.pop("coordinator", UNSET)

        def _parse_coordinator_folder_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                coordinator_folder_ids_type_0 = []
                _coordinator_folder_ids_type_0 = data
                for coordinator_folder_ids_type_0_item_data in (_coordinator_folder_ids_type_0):
                    coordinator_folder_ids_type_0_item = UUID(coordinator_folder_ids_type_0_item_data)



                    coordinator_folder_ids_type_0.append(coordinator_folder_ids_type_0_item)

                return coordinator_folder_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        coordinator_folder_ids = _parse_coordinator_folder_ids(d.pop("coordinatorFolderIds", UNSET))


        task_capabilities_dto = cls(
            edit=edit,
            reassign=reassign,
            statuses=statuses,
            due=due,
            priority=priority,
            delete=delete,
            review=review,
            coordinator=coordinator,
            coordinator_folder_ids=coordinator_folder_ids,
        )

        return task_capabilities_dto

