from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.conversation_revenue_contact_dto import ConversationRevenueContactDto
  from ..models.conversation_revenue_row_dto import ConversationRevenueRowDto





T = TypeVar("T", bound="ConversationRevenueDto")



@_attrs_define
class ConversationRevenueDto:
    

    report: None | str | Unset = UNSET
    by: None | str | Unset = UNSET
    """ Chiều phân nhóm, tuỳ báo cáo: staff, branch, source hoặc lifecycle """
    kind: None | str | Unset = UNSET
    """ Loại """
    window_days: int | Unset = UNSET
    """ Số ngày sau tương tác mà khoản thu vẫn được tính """
    from_: datetime.date | Unset = UNSET
    """ Từ ngày """
    to: datetime.date | Unset = UNSET
    """ Đến ngày """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    message: None | str | Unset = UNSET
    """ Nội dung """
    conversations: int | Unset = UNSET
    """ Các hội thoại """
    contacts: int | Unset = UNSET
    """ Các khách hàng """
    paying_contacts: int | Unset = UNSET
    new_paying_contacts: int | Unset = UNSET
    amount: float | Unset = UNSET
    """ Số tiền, VND """
    rows: list[ConversationRevenueRowDto] | None | Unset = UNSET
    """ Các dòng """
    items: list[ConversationRevenueContactDto] | None | Unset = UNSET
    """ Danh sách các dòng """
    truncated: bool | Unset = UNSET
    """ Danh sách đã bị cắt bớt """
    scope_restricted: bool | Unset = UNSET
    """ Số liệu chỉ gồm phần bạn được xem """
    metric_version: None | str | Unset = UNSET
    """ Phiên bản cách tính """





    def to_dict(self) -> dict[str, Any]:
        from ..models.conversation_revenue_contact_dto import ConversationRevenueContactDto # noqa: PLC0415
        from ..models.conversation_revenue_row_dto import ConversationRevenueRowDto # noqa: PLC0415
        report: None | str | Unset
        if isinstance(self.report, Unset):
            report = UNSET
        else:
            report = self.report

        by: None | str | Unset
        if isinstance(self.by, Unset):
            by = UNSET
        else:
            by = self.by

        kind: None | str | Unset
        if isinstance(self.kind, Unset):
            kind = UNSET
        else:
            kind = self.kind

        window_days = self.window_days

        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_.isoformat()

        to: str | Unset = UNSET
        if not isinstance(self.to, Unset):
            to = self.to.isoformat()

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        message: None | str | Unset
        if isinstance(self.message, Unset):
            message = UNSET
        else:
            message = self.message

        conversations = self.conversations

        contacts = self.contacts

        paying_contacts = self.paying_contacts

        new_paying_contacts = self.new_paying_contacts

        amount = self.amount

        rows: list[dict[str, Any]] | None | Unset
        if isinstance(self.rows, Unset):
            rows = UNSET
        elif isinstance(self.rows, list):
            rows = []
            for rows_type_0_item_data in self.rows:
                rows_type_0_item = rows_type_0_item_data.to_dict()
                rows.append(rows_type_0_item)


        else:
            rows = self.rows

        items: list[dict[str, Any]] | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)


        else:
            items = self.items

        truncated = self.truncated

        scope_restricted = self.scope_restricted

        metric_version: None | str | Unset
        if isinstance(self.metric_version, Unset):
            metric_version = UNSET
        else:
            metric_version = self.metric_version


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if report is not UNSET:
            field_dict["report"] = report
        if by is not UNSET:
            field_dict["by"] = by
        if kind is not UNSET:
            field_dict["kind"] = kind
        if window_days is not UNSET:
            field_dict["windowDays"] = window_days
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if status is not UNSET:
            field_dict["status"] = status
        if message is not UNSET:
            field_dict["message"] = message
        if conversations is not UNSET:
            field_dict["conversations"] = conversations
        if contacts is not UNSET:
            field_dict["contacts"] = contacts
        if paying_contacts is not UNSET:
            field_dict["payingContacts"] = paying_contacts
        if new_paying_contacts is not UNSET:
            field_dict["newPayingContacts"] = new_paying_contacts
        if amount is not UNSET:
            field_dict["amount"] = amount
        if rows is not UNSET:
            field_dict["rows"] = rows
        if items is not UNSET:
            field_dict["items"] = items
        if truncated is not UNSET:
            field_dict["truncated"] = truncated
        if scope_restricted is not UNSET:
            field_dict["scopeRestricted"] = scope_restricted
        if metric_version is not UNSET:
            field_dict["metricVersion"] = metric_version

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.conversation_revenue_contact_dto import ConversationRevenueContactDto # noqa: PLC0415
        from ..models.conversation_revenue_row_dto import ConversationRevenueRowDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_report(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        report = _parse_report(d.pop("report", UNSET))


        def _parse_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        by = _parse_by(d.pop("by", UNSET))


        def _parse_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        kind = _parse_kind(d.pop("kind", UNSET))


        window_days = d.pop("windowDays", UNSET)

        _from_ = d.pop("from", UNSET)
        from_: datetime.date | Unset
        if isinstance(_from_,  Unset):
            from_ = UNSET
        else:
            from_ = datetime.date.fromisoformat(_from_)




        _to = d.pop("to", UNSET)
        to: datetime.date | Unset
        if isinstance(_to,  Unset):
            to = UNSET
        else:
            to = datetime.date.fromisoformat(_to)




        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        message = _parse_message(d.pop("message", UNSET))


        conversations = d.pop("conversations", UNSET)

        contacts = d.pop("contacts", UNSET)

        paying_contacts = d.pop("payingContacts", UNSET)

        new_paying_contacts = d.pop("newPayingContacts", UNSET)

        amount = d.pop("amount", UNSET)

        def _parse_rows(data: object) -> list[ConversationRevenueRowDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rows_type_0 = []
                _rows_type_0 = data
                for rows_type_0_item_data in (_rows_type_0):
                    rows_type_0_item = ConversationRevenueRowDto.from_dict(rows_type_0_item_data)



                    rows_type_0.append(rows_type_0_item)

                return rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ConversationRevenueRowDto] | None | Unset, data)

        rows = _parse_rows(d.pop("rows", UNSET))


        def _parse_items(data: object) -> list[ConversationRevenueContactDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in (_items_type_0):
                    items_type_0_item = ConversationRevenueContactDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ConversationRevenueContactDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        truncated = d.pop("truncated", UNSET)

        scope_restricted = d.pop("scopeRestricted", UNSET)

        def _parse_metric_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        metric_version = _parse_metric_version(d.pop("metricVersion", UNSET))


        conversation_revenue_dto = cls(
            report=report,
            by=by,
            kind=kind,
            window_days=window_days,
            from_=from_,
            to=to,
            status=status,
            message=message,
            conversations=conversations,
            contacts=contacts,
            paying_contacts=paying_contacts,
            new_paying_contacts=new_paying_contacts,
            amount=amount,
            rows=rows,
            items=items,
            truncated=truncated,
            scope_restricted=scope_restricted,
            metric_version=metric_version,
        )

        return conversation_revenue_dto

