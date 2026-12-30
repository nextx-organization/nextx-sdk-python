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






T = TypeVar("T", bound="CallScriptDetailDto")



@_attrs_define
class CallScriptDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    sections: Any | Unset = UNSET
    """ Các phần của kịch bản """
    queue_ids: list[UUID] | None | Unset = UNSET
    """ Id các hàng chờ dùng kịch bản này """
    campaign_ids: list[UUID] | None | Unset = UNSET
    """ Id các chiến dịch gọi dùng kịch bản này """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    published_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm đưa vào dùng """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        sections = self.sections

        queue_ids: list[str] | None | Unset
        if isinstance(self.queue_ids, Unset):
            queue_ids = UNSET
        elif isinstance(self.queue_ids, list):
            queue_ids = []
            for queue_ids_type_0_item_data in self.queue_ids:
                queue_ids_type_0_item = str(queue_ids_type_0_item_data)
                queue_ids.append(queue_ids_type_0_item)


        else:
            queue_ids = self.queue_ids

        campaign_ids: list[str] | None | Unset
        if isinstance(self.campaign_ids, Unset):
            campaign_ids = UNSET
        elif isinstance(self.campaign_ids, list):
            campaign_ids = []
            for campaign_ids_type_0_item_data in self.campaign_ids:
                campaign_ids_type_0_item = str(campaign_ids_type_0_item_data)
                campaign_ids.append(campaign_ids_type_0_item)


        else:
            campaign_ids = self.campaign_ids

        is_active = self.is_active

        published_at: None | str | Unset
        if isinstance(self.published_at, Unset):
            published_at = UNSET
        elif isinstance(self.published_at, datetime.datetime):
            published_at = self.published_at.isoformat()
        else:
            published_at = self.published_at

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if sections is not UNSET:
            field_dict["sections"] = sections
        if queue_ids is not UNSET:
            field_dict["queueIds"] = queue_ids
        if campaign_ids is not UNSET:
            field_dict["campaignIds"] = campaign_ids
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if published_at is not UNSET:
            field_dict["publishedAt"] = published_at
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        sections = d.pop("sections", UNSET)

        def _parse_queue_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                queue_ids_type_0 = []
                _queue_ids_type_0 = data
                for queue_ids_type_0_item_data in (_queue_ids_type_0):
                    queue_ids_type_0_item = UUID(queue_ids_type_0_item_data)



                    queue_ids_type_0.append(queue_ids_type_0_item)

                return queue_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        queue_ids = _parse_queue_ids(d.pop("queueIds", UNSET))


        def _parse_campaign_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                campaign_ids_type_0 = []
                _campaign_ids_type_0 = data
                for campaign_ids_type_0_item_data in (_campaign_ids_type_0):
                    campaign_ids_type_0_item = UUID(campaign_ids_type_0_item_data)



                    campaign_ids_type_0.append(campaign_ids_type_0_item)

                return campaign_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        campaign_ids = _parse_campaign_ids(d.pop("campaignIds", UNSET))


        is_active = d.pop("isActive", UNSET)

        def _parse_published_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                published_at_type_0 = datetime.datetime.fromisoformat(data)



                return published_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        published_at = _parse_published_at(d.pop("publishedAt", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        call_script_detail_dto = cls(
            id=id,
            name=name,
            sections=sections,
            queue_ids=queue_ids,
            campaign_ids=campaign_ids,
            is_active=is_active,
            published_at=published_at,
            created_at=created_at,
        )

        return call_script_detail_dto

