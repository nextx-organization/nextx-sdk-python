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






T = TypeVar("T", bound="AdAccountDto")



@_attrs_define
class AdAccountDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    channel_account_id: UUID | Unset = UNSET
    """ Id tài khoản kênh: trang Facebook, Zalo OA, gian hàng """
    page_name: None | str | Unset = UNSET
    """ Tên trang đang nối """
    ad_account_id: None | str | Unset = UNSET
    """ Mã tài khoản quảng cáo trên nền tảng """
    name: None | str | Unset = UNSET
    """ Tên """
    currency: None | str | Unset = UNSET
    """ Loại tiền """
    timezone_name: None | str | Unset = UNSET
    """ Múi giờ của tài khoản quảng cáo """
    is_linked: bool | Unset = UNSET
    """ Tài khoản có đang nối với kênh không """
    can_manage: bool | None | Unset = UNSET
    """ Tài khoản kết nối có quyền quản lý quảng cáo không, `null` khi chưa rõ """
    last_synced_at: datetime.datetime | None | Unset = UNSET
    """ Lần đồng bộ gần nhất """
    last_sync_error: None | str | Unset = UNSET
    """ Lỗi của lần đồng bộ gần nhất """
    funding_source: None | str | Unset = UNSET
    """ Phương thức thanh toán do nền tảng trả về, `null` khi không đọc được """
    platform: None | str | Unset = UNSET
    """ Nền tảng quảng cáo """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        channel_account_id: str | Unset = UNSET
        if not isinstance(self.channel_account_id, Unset):
            channel_account_id = str(self.channel_account_id)

        page_name: None | str | Unset
        if isinstance(self.page_name, Unset):
            page_name = UNSET
        else:
            page_name = self.page_name

        ad_account_id: None | str | Unset
        if isinstance(self.ad_account_id, Unset):
            ad_account_id = UNSET
        else:
            ad_account_id = self.ad_account_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        timezone_name: None | str | Unset
        if isinstance(self.timezone_name, Unset):
            timezone_name = UNSET
        else:
            timezone_name = self.timezone_name

        is_linked = self.is_linked

        can_manage: bool | None | Unset
        if isinstance(self.can_manage, Unset):
            can_manage = UNSET
        else:
            can_manage = self.can_manage

        last_synced_at: None | str | Unset
        if isinstance(self.last_synced_at, Unset):
            last_synced_at = UNSET
        elif isinstance(self.last_synced_at, datetime.datetime):
            last_synced_at = self.last_synced_at.isoformat()
        else:
            last_synced_at = self.last_synced_at

        last_sync_error: None | str | Unset
        if isinstance(self.last_sync_error, Unset):
            last_sync_error = UNSET
        else:
            last_sync_error = self.last_sync_error

        funding_source: None | str | Unset
        if isinstance(self.funding_source, Unset):
            funding_source = UNSET
        else:
            funding_source = self.funding_source

        platform: None | str | Unset
        if isinstance(self.platform, Unset):
            platform = UNSET
        else:
            platform = self.platform


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if channel_account_id is not UNSET:
            field_dict["channelAccountId"] = channel_account_id
        if page_name is not UNSET:
            field_dict["pageName"] = page_name
        if ad_account_id is not UNSET:
            field_dict["adAccountId"] = ad_account_id
        if name is not UNSET:
            field_dict["name"] = name
        if currency is not UNSET:
            field_dict["currency"] = currency
        if timezone_name is not UNSET:
            field_dict["timezoneName"] = timezone_name
        if is_linked is not UNSET:
            field_dict["isLinked"] = is_linked
        if can_manage is not UNSET:
            field_dict["canManage"] = can_manage
        if last_synced_at is not UNSET:
            field_dict["lastSyncedAt"] = last_synced_at
        if last_sync_error is not UNSET:
            field_dict["lastSyncError"] = last_sync_error
        if funding_source is not UNSET:
            field_dict["fundingSource"] = funding_source
        if platform is not UNSET:
            field_dict["platform"] = platform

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




        _channel_account_id = d.pop("channelAccountId", UNSET)
        channel_account_id: UUID | Unset
        if isinstance(_channel_account_id,  Unset):
            channel_account_id = UNSET
        else:
            channel_account_id = UUID(_channel_account_id)




        def _parse_page_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        page_name = _parse_page_name(d.pop("pageName", UNSET))


        def _parse_ad_account_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ad_account_id = _parse_ad_account_id(d.pop("adAccountId", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))


        def _parse_timezone_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        timezone_name = _parse_timezone_name(d.pop("timezoneName", UNSET))


        is_linked = d.pop("isLinked", UNSET)

        def _parse_can_manage(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        can_manage = _parse_can_manage(d.pop("canManage", UNSET))


        def _parse_last_synced_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_synced_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_synced_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_synced_at = _parse_last_synced_at(d.pop("lastSyncedAt", UNSET))


        def _parse_last_sync_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_sync_error = _parse_last_sync_error(d.pop("lastSyncError", UNSET))


        def _parse_funding_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        funding_source = _parse_funding_source(d.pop("fundingSource", UNSET))


        def _parse_platform(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        platform = _parse_platform(d.pop("platform", UNSET))


        ad_account_dto = cls(
            id=id,
            channel_account_id=channel_account_id,
            page_name=page_name,
            ad_account_id=ad_account_id,
            name=name,
            currency=currency,
            timezone_name=timezone_name,
            is_linked=is_linked,
            can_manage=can_manage,
            last_synced_at=last_synced_at,
            last_sync_error=last_sync_error,
            funding_source=funding_source,
            platform=platform,
        )

        return ad_account_dto

