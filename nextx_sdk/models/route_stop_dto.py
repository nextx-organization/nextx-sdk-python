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






T = TypeVar("T", bound="RouteStopDto")



@_attrs_define
class RouteStopDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    route_id: UUID | Unset = UNSET
    """ Id tuyến """
    outlet_id: UUID | Unset = UNSET
    """ Id điểm bán """
    outlet_name: None | str | Unset = UNSET
    """ Tên điểm bán """
    visit_order: int | Unset = UNSET
    """ Thứ tự ghé """
    planned_duration_min: int | None | Unset = UNSET
    """ Thời gian dự kiến, phút """
    gps_lat: float | None | Unset = UNSET
    """ Vĩ độ """
    gps_lng: float | None | Unset = UNSET
    """ Kinh độ """
    address: None | str | Unset = UNSET
    """ Địa chỉ """
    is_outlet_deleted: bool | Unset = UNSET
    """ Điểm bán đã xoá """
    visit_days: list[int] | None | Unset = UNSET
    """ Các ngày ghé """
    week_of_month: list[int] | None | Unset = UNSET
    """ Tuần trong tháng """
    order_count: int | None | Unset = UNSET
    """ Số đơn hàng """
    order_revenue: float | None | Unset = UNSET
    """ Doanh thu từ đơn, VND """
    last_order_at: datetime.datetime | None | Unset = UNSET
    """ Đơn gần nhất lúc """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        route_id: str | Unset = UNSET
        if not isinstance(self.route_id, Unset):
            route_id = str(self.route_id)

        outlet_id: str | Unset = UNSET
        if not isinstance(self.outlet_id, Unset):
            outlet_id = str(self.outlet_id)

        outlet_name: None | str | Unset
        if isinstance(self.outlet_name, Unset):
            outlet_name = UNSET
        else:
            outlet_name = self.outlet_name

        visit_order = self.visit_order

        planned_duration_min: int | None | Unset
        if isinstance(self.planned_duration_min, Unset):
            planned_duration_min = UNSET
        else:
            planned_duration_min = self.planned_duration_min

        gps_lat: float | None | Unset
        if isinstance(self.gps_lat, Unset):
            gps_lat = UNSET
        else:
            gps_lat = self.gps_lat

        gps_lng: float | None | Unset
        if isinstance(self.gps_lng, Unset):
            gps_lng = UNSET
        else:
            gps_lng = self.gps_lng

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        is_outlet_deleted = self.is_outlet_deleted

        visit_days: list[int] | None | Unset
        if isinstance(self.visit_days, Unset):
            visit_days = UNSET
        elif isinstance(self.visit_days, list):
            visit_days = self.visit_days


        else:
            visit_days = self.visit_days

        week_of_month: list[int] | None | Unset
        if isinstance(self.week_of_month, Unset):
            week_of_month = UNSET
        elif isinstance(self.week_of_month, list):
            week_of_month = self.week_of_month


        else:
            week_of_month = self.week_of_month

        order_count: int | None | Unset
        if isinstance(self.order_count, Unset):
            order_count = UNSET
        else:
            order_count = self.order_count

        order_revenue: float | None | Unset
        if isinstance(self.order_revenue, Unset):
            order_revenue = UNSET
        else:
            order_revenue = self.order_revenue

        last_order_at: None | str | Unset
        if isinstance(self.last_order_at, Unset):
            last_order_at = UNSET
        elif isinstance(self.last_order_at, datetime.datetime):
            last_order_at = self.last_order_at.isoformat()
        else:
            last_order_at = self.last_order_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if route_id is not UNSET:
            field_dict["routeId"] = route_id
        if outlet_id is not UNSET:
            field_dict["outletId"] = outlet_id
        if outlet_name is not UNSET:
            field_dict["outletName"] = outlet_name
        if visit_order is not UNSET:
            field_dict["visitOrder"] = visit_order
        if planned_duration_min is not UNSET:
            field_dict["plannedDurationMin"] = planned_duration_min
        if gps_lat is not UNSET:
            field_dict["gpsLat"] = gps_lat
        if gps_lng is not UNSET:
            field_dict["gpsLng"] = gps_lng
        if address is not UNSET:
            field_dict["address"] = address
        if is_outlet_deleted is not UNSET:
            field_dict["isOutletDeleted"] = is_outlet_deleted
        if visit_days is not UNSET:
            field_dict["visitDays"] = visit_days
        if week_of_month is not UNSET:
            field_dict["weekOfMonth"] = week_of_month
        if order_count is not UNSET:
            field_dict["orderCount"] = order_count
        if order_revenue is not UNSET:
            field_dict["orderRevenue"] = order_revenue
        if last_order_at is not UNSET:
            field_dict["lastOrderAt"] = last_order_at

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




        _route_id = d.pop("routeId", UNSET)
        route_id: UUID | Unset
        if isinstance(_route_id,  Unset):
            route_id = UNSET
        else:
            route_id = UUID(_route_id)




        _outlet_id = d.pop("outletId", UNSET)
        outlet_id: UUID | Unset
        if isinstance(_outlet_id,  Unset):
            outlet_id = UNSET
        else:
            outlet_id = UUID(_outlet_id)




        def _parse_outlet_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outlet_name = _parse_outlet_name(d.pop("outletName", UNSET))


        visit_order = d.pop("visitOrder", UNSET)

        def _parse_planned_duration_min(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        planned_duration_min = _parse_planned_duration_min(d.pop("plannedDurationMin", UNSET))


        def _parse_gps_lat(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        gps_lat = _parse_gps_lat(d.pop("gpsLat", UNSET))


        def _parse_gps_lng(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        gps_lng = _parse_gps_lng(d.pop("gpsLng", UNSET))


        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))


        is_outlet_deleted = d.pop("isOutletDeleted", UNSET)

        def _parse_visit_days(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                visit_days_type_0 = cast(list[int], data)

                return visit_days_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        visit_days = _parse_visit_days(d.pop("visitDays", UNSET))


        def _parse_week_of_month(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                week_of_month_type_0 = cast(list[int], data)

                return week_of_month_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        week_of_month = _parse_week_of_month(d.pop("weekOfMonth", UNSET))


        def _parse_order_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        order_count = _parse_order_count(d.pop("orderCount", UNSET))


        def _parse_order_revenue(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        order_revenue = _parse_order_revenue(d.pop("orderRevenue", UNSET))


        def _parse_last_order_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_order_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_order_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_order_at = _parse_last_order_at(d.pop("lastOrderAt", UNSET))


        route_stop_dto = cls(
            id=id,
            route_id=route_id,
            outlet_id=outlet_id,
            outlet_name=outlet_name,
            visit_order=visit_order,
            planned_duration_min=planned_duration_min,
            gps_lat=gps_lat,
            gps_lng=gps_lng,
            address=address,
            is_outlet_deleted=is_outlet_deleted,
            visit_days=visit_days,
            week_of_month=week_of_month,
            order_count=order_count,
            order_revenue=order_revenue,
            last_order_at=last_order_at,
        )

        return route_stop_dto

