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






T = TypeVar("T", bound="QuotationSummaryDto")



@_attrs_define
class QuotationSummaryDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    title: None | str | Unset = UNSET
    """ Tiêu đề """
    contact_id: None | Unset | UUID = UNSET
    """ Id khách hàng trong CRM """
    contact_name: None | str | Unset = UNSET
    """ Tên khách """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    total: float | Unset = UNSET
    """ Tổng cộng """
    sent_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm gửi """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    converted_order_code: None | str | Unset = UNSET
    """ Mã đơn đã tạo từ đây """
    converted_order_id: None | Unset | UUID = UNSET
    """ Id đơn đã tạo từ đây """
    opportunity_id: None | Unset | UUID = UNSET
    """ Id cơ hội bán hàng """
    opportunity_code: None | str | Unset = UNSET
    """ Mã cơ hội """
    opportunity_title: None | str | Unset = UNSET
    """ Tên cơ hội """
    assignee_id: None | Unset | UUID = UNSET
    """ Id người được giao """
    assignee_name: None | str | Unset = UNSET
    """ Người phụ trách """
    valid_until: datetime.date | None | Unset = UNSET
    """ Có hiệu lực đến ngày """
    has_share_link: bool | Unset = UNSET
    """ Đã có đường dẫn chia sẻ """
    share_view_count: int | Unset = UNSET
    """ Số lượt xem """
    share_last_viewed_at: datetime.datetime | None | Unset = UNSET
    """ Khách xem lần cuối lúc """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        contact_id: None | str | Unset
        if isinstance(self.contact_id, Unset):
            contact_id = UNSET
        elif isinstance(self.contact_id, UUID):
            contact_id = str(self.contact_id)
        else:
            contact_id = self.contact_id

        contact_name: None | str | Unset
        if isinstance(self.contact_name, Unset):
            contact_name = UNSET
        else:
            contact_name = self.contact_name

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        total = self.total

        sent_at: None | str | Unset
        if isinstance(self.sent_at, Unset):
            sent_at = UNSET
        elif isinstance(self.sent_at, datetime.datetime):
            sent_at = self.sent_at.isoformat()
        else:
            sent_at = self.sent_at

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        converted_order_code: None | str | Unset
        if isinstance(self.converted_order_code, Unset):
            converted_order_code = UNSET
        else:
            converted_order_code = self.converted_order_code

        converted_order_id: None | str | Unset
        if isinstance(self.converted_order_id, Unset):
            converted_order_id = UNSET
        elif isinstance(self.converted_order_id, UUID):
            converted_order_id = str(self.converted_order_id)
        else:
            converted_order_id = self.converted_order_id

        opportunity_id: None | str | Unset
        if isinstance(self.opportunity_id, Unset):
            opportunity_id = UNSET
        elif isinstance(self.opportunity_id, UUID):
            opportunity_id = str(self.opportunity_id)
        else:
            opportunity_id = self.opportunity_id

        opportunity_code: None | str | Unset
        if isinstance(self.opportunity_code, Unset):
            opportunity_code = UNSET
        else:
            opportunity_code = self.opportunity_code

        opportunity_title: None | str | Unset
        if isinstance(self.opportunity_title, Unset):
            opportunity_title = UNSET
        else:
            opportunity_title = self.opportunity_title

        assignee_id: None | str | Unset
        if isinstance(self.assignee_id, Unset):
            assignee_id = UNSET
        elif isinstance(self.assignee_id, UUID):
            assignee_id = str(self.assignee_id)
        else:
            assignee_id = self.assignee_id

        assignee_name: None | str | Unset
        if isinstance(self.assignee_name, Unset):
            assignee_name = UNSET
        else:
            assignee_name = self.assignee_name

        valid_until: None | str | Unset
        if isinstance(self.valid_until, Unset):
            valid_until = UNSET
        elif isinstance(self.valid_until, datetime.date):
            valid_until = self.valid_until.isoformat()
        else:
            valid_until = self.valid_until

        has_share_link = self.has_share_link

        share_view_count = self.share_view_count

        share_last_viewed_at: None | str | Unset
        if isinstance(self.share_last_viewed_at, Unset):
            share_last_viewed_at = UNSET
        elif isinstance(self.share_last_viewed_at, datetime.datetime):
            share_last_viewed_at = self.share_last_viewed_at.isoformat()
        else:
            share_last_viewed_at = self.share_last_viewed_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if title is not UNSET:
            field_dict["title"] = title
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if status is not UNSET:
            field_dict["status"] = status
        if total is not UNSET:
            field_dict["total"] = total
        if sent_at is not UNSET:
            field_dict["sentAt"] = sent_at
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if converted_order_code is not UNSET:
            field_dict["convertedOrderCode"] = converted_order_code
        if converted_order_id is not UNSET:
            field_dict["convertedOrderId"] = converted_order_id
        if opportunity_id is not UNSET:
            field_dict["opportunityId"] = opportunity_id
        if opportunity_code is not UNSET:
            field_dict["opportunityCode"] = opportunity_code
        if opportunity_title is not UNSET:
            field_dict["opportunityTitle"] = opportunity_title
        if assignee_id is not UNSET:
            field_dict["assigneeId"] = assignee_id
        if assignee_name is not UNSET:
            field_dict["assigneeName"] = assignee_name
        if valid_until is not UNSET:
            field_dict["validUntil"] = valid_until
        if has_share_link is not UNSET:
            field_dict["hasShareLink"] = has_share_link
        if share_view_count is not UNSET:
            field_dict["shareViewCount"] = share_view_count
        if share_last_viewed_at is not UNSET:
            field_dict["shareLastViewedAt"] = share_last_viewed_at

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




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))


        def _parse_contact_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contact_id_type_0 = UUID(data)



                return contact_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        contact_id = _parse_contact_id(d.pop("contactId", UNSET))


        def _parse_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_name = _parse_contact_name(d.pop("contactName", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        total = d.pop("total", UNSET)

        def _parse_sent_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sent_at_type_0 = datetime.datetime.fromisoformat(data)



                return sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        sent_at = _parse_sent_at(d.pop("sentAt", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_converted_order_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        converted_order_code = _parse_converted_order_code(d.pop("convertedOrderCode", UNSET))


        def _parse_converted_order_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                converted_order_id_type_0 = UUID(data)



                return converted_order_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        converted_order_id = _parse_converted_order_id(d.pop("convertedOrderId", UNSET))


        def _parse_opportunity_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                opportunity_id_type_0 = UUID(data)



                return opportunity_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        opportunity_id = _parse_opportunity_id(d.pop("opportunityId", UNSET))


        def _parse_opportunity_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        opportunity_code = _parse_opportunity_code(d.pop("opportunityCode", UNSET))


        def _parse_opportunity_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        opportunity_title = _parse_opportunity_title(d.pop("opportunityTitle", UNSET))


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


        def _parse_assignee_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assignee_name = _parse_assignee_name(d.pop("assigneeName", UNSET))


        def _parse_valid_until(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                valid_until_type_0 = datetime.date.fromisoformat(data)



                return valid_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        valid_until = _parse_valid_until(d.pop("validUntil", UNSET))


        has_share_link = d.pop("hasShareLink", UNSET)

        share_view_count = d.pop("shareViewCount", UNSET)

        def _parse_share_last_viewed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                share_last_viewed_at_type_0 = datetime.datetime.fromisoformat(data)



                return share_last_viewed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        share_last_viewed_at = _parse_share_last_viewed_at(d.pop("shareLastViewedAt", UNSET))


        quotation_summary_dto = cls(
            id=id,
            code=code,
            title=title,
            contact_id=contact_id,
            contact_name=contact_name,
            status=status,
            total=total,
            sent_at=sent_at,
            created_at=created_at,
            converted_order_code=converted_order_code,
            converted_order_id=converted_order_id,
            opportunity_id=opportunity_id,
            opportunity_code=opportunity_code,
            opportunity_title=opportunity_title,
            assignee_id=assignee_id,
            assignee_name=assignee_name,
            valid_until=valid_until,
            has_share_link=has_share_link,
            share_view_count=share_view_count,
            share_last_viewed_at=share_last_viewed_at,
        )

        return quotation_summary_dto

