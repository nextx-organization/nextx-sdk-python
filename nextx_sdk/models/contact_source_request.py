from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ContactSourceRequest")



@_attrs_define
class ContactSourceRequest:
    

    crm_filter: Any | Unset = UNSET
    """ Bộ lọc khách CRM; chọn một trong `crmFilter`, `segmentId`, `contactIds` """
    segment_id: None | Unset | UUID = UNSET
    """ Id tệp khách """
    contact_ids: list[UUID] | None | Unset = UNSET
    """ Id các khách hàng trong CRM """
    exclude_called_last_7_days: bool | None | Unset = UNSET
    """ Bỏ khách đã được gọi trong 7 ngày qua """
    exclude_other_running: bool | None | Unset = UNSET
    """ Bỏ khách đang nằm trong chiến dịch khác đang chạy """





    def to_dict(self) -> dict[str, Any]:
        crm_filter = self.crm_filter

        segment_id: None | str | Unset
        if isinstance(self.segment_id, Unset):
            segment_id = UNSET
        elif isinstance(self.segment_id, UUID):
            segment_id = str(self.segment_id)
        else:
            segment_id = self.segment_id

        contact_ids: list[str] | None | Unset
        if isinstance(self.contact_ids, Unset):
            contact_ids = UNSET
        elif isinstance(self.contact_ids, list):
            contact_ids = []
            for contact_ids_type_0_item_data in self.contact_ids:
                contact_ids_type_0_item = str(contact_ids_type_0_item_data)
                contact_ids.append(contact_ids_type_0_item)


        else:
            contact_ids = self.contact_ids

        exclude_called_last_7_days: bool | None | Unset
        if isinstance(self.exclude_called_last_7_days, Unset):
            exclude_called_last_7_days = UNSET
        else:
            exclude_called_last_7_days = self.exclude_called_last_7_days

        exclude_other_running: bool | None | Unset
        if isinstance(self.exclude_other_running, Unset):
            exclude_other_running = UNSET
        else:
            exclude_other_running = self.exclude_other_running


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if crm_filter is not UNSET:
            field_dict["crmFilter"] = crm_filter
        if segment_id is not UNSET:
            field_dict["segmentId"] = segment_id
        if contact_ids is not UNSET:
            field_dict["contactIds"] = contact_ids
        if exclude_called_last_7_days is not UNSET:
            field_dict["excludeCalledLast7Days"] = exclude_called_last_7_days
        if exclude_other_running is not UNSET:
            field_dict["excludeOtherRunning"] = exclude_other_running

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        crm_filter = d.pop("crmFilter", UNSET)

        def _parse_segment_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                segment_id_type_0 = UUID(data)



                return segment_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        segment_id = _parse_segment_id(d.pop("segmentId", UNSET))


        def _parse_contact_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                contact_ids_type_0 = []
                _contact_ids_type_0 = data
                for contact_ids_type_0_item_data in (_contact_ids_type_0):
                    contact_ids_type_0_item = UUID(contact_ids_type_0_item_data)



                    contact_ids_type_0.append(contact_ids_type_0_item)

                return contact_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        contact_ids = _parse_contact_ids(d.pop("contactIds", UNSET))


        def _parse_exclude_called_last_7_days(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        exclude_called_last_7_days = _parse_exclude_called_last_7_days(d.pop("excludeCalledLast7Days", UNSET))


        def _parse_exclude_other_running(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        exclude_other_running = _parse_exclude_other_running(d.pop("excludeOtherRunning", UNSET))


        contact_source_request = cls(
            crm_filter=crm_filter,
            segment_id=segment_id,
            contact_ids=contact_ids,
            exclude_called_last_7_days=exclude_called_last_7_days,
            exclude_other_running=exclude_other_running,
        )

        return contact_source_request

