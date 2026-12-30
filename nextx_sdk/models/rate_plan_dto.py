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
  from ..models.rate_plan_price import RatePlanPrice





T = TypeVar("T", bound="RatePlanDto")



@_attrs_define
class RatePlanDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    from_: datetime.date | Unset = UNSET
    """ Từ ngày """
    to: datetime.date | Unset = UNSET
    """ Đến ngày """
    group_ids: list[UUID] | None | Unset = UNSET
    """ Id các nhóm khách áp dụng, rỗng là mọi khách """
    channels: list[str] | None | Unset = UNSET
    """ Các kênh bán áp dụng, rỗng là mọi kênh """
    mode: None | str | Unset = UNSET
    """ Cách tính giá: `percent_off` giảm %, `percent_up` tăng %, `fixed` giá cố định """
    percent: float | Unset = UNSET
    """ Tỷ lệ, % """
    prices: list[RatePlanPrice] | None | Unset = UNSET
    """ Giá từng loại phòng, có khi `mode` là `fixed` """
    priority: int | Unset = UNSET
    """ Mức ưu tiên """





    def to_dict(self) -> dict[str, Any]:
        from ..models.rate_plan_price import RatePlanPrice # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_.isoformat()

        to: str | Unset = UNSET
        if not isinstance(self.to, Unset):
            to = self.to.isoformat()

        group_ids: list[str] | None | Unset
        if isinstance(self.group_ids, Unset):
            group_ids = UNSET
        elif isinstance(self.group_ids, list):
            group_ids = []
            for group_ids_type_0_item_data in self.group_ids:
                group_ids_type_0_item = str(group_ids_type_0_item_data)
                group_ids.append(group_ids_type_0_item)


        else:
            group_ids = self.group_ids

        channels: list[str] | None | Unset
        if isinstance(self.channels, Unset):
            channels = UNSET
        elif isinstance(self.channels, list):
            channels = self.channels


        else:
            channels = self.channels

        mode: None | str | Unset
        if isinstance(self.mode, Unset):
            mode = UNSET
        else:
            mode = self.mode

        percent = self.percent

        prices: list[dict[str, Any]] | None | Unset
        if isinstance(self.prices, Unset):
            prices = UNSET
        elif isinstance(self.prices, list):
            prices = []
            for prices_type_0_item_data in self.prices:
                prices_type_0_item = prices_type_0_item_data.to_dict()
                prices.append(prices_type_0_item)


        else:
            prices = self.prices

        priority = self.priority


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if group_ids is not UNSET:
            field_dict["groupIds"] = group_ids
        if channels is not UNSET:
            field_dict["channels"] = channels
        if mode is not UNSET:
            field_dict["mode"] = mode
        if percent is not UNSET:
            field_dict["percent"] = percent
        if prices is not UNSET:
            field_dict["prices"] = prices
        if priority is not UNSET:
            field_dict["priority"] = priority

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rate_plan_price import RatePlanPrice # noqa: PLC0415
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




        def _parse_group_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                group_ids_type_0 = []
                _group_ids_type_0 = data
                for group_ids_type_0_item_data in (_group_ids_type_0):
                    group_ids_type_0_item = UUID(group_ids_type_0_item_data)



                    group_ids_type_0.append(group_ids_type_0_item)

                return group_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        group_ids = _parse_group_ids(d.pop("groupIds", UNSET))


        def _parse_channels(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                channels_type_0 = cast(list[str], data)

                return channels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        channels = _parse_channels(d.pop("channels", UNSET))


        def _parse_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mode = _parse_mode(d.pop("mode", UNSET))


        percent = d.pop("percent", UNSET)

        def _parse_prices(data: object) -> list[RatePlanPrice] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                prices_type_0 = []
                _prices_type_0 = data
                for prices_type_0_item_data in (_prices_type_0):
                    prices_type_0_item = RatePlanPrice.from_dict(prices_type_0_item_data)



                    prices_type_0.append(prices_type_0_item)

                return prices_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RatePlanPrice] | None | Unset, data)

        prices = _parse_prices(d.pop("prices", UNSET))


        priority = d.pop("priority", UNSET)

        rate_plan_dto = cls(
            id=id,
            name=name,
            from_=from_,
            to=to,
            group_ids=group_ids,
            channels=channels,
            mode=mode,
            percent=percent,
            prices=prices,
            priority=priority,
        )

        return rate_plan_dto

