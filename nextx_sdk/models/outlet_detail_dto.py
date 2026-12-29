from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.outlet_detail_dto_outlet_status import check_outlet_detail_dto_outlet_status
from ..models.outlet_detail_dto_outlet_status import OutletDetailDtoOutletStatus
from ..models.outlet_detail_dto_visit_frequency import check_outlet_detail_dto_visit_frequency
from ..models.outlet_detail_dto_visit_frequency import OutletDetailDtoVisitFrequency
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.outlet_photo_dto import OutletPhotoDto
  from ..models.outlet_route_dto import OutletRouteDto
  from ..models.outlet_stats_dto import OutletStatsDto
  from ..models.tier_history_entry_dto import TierHistoryEntryDto





T = TypeVar("T", bound="OutletDetailDto")



@_attrs_define
class OutletDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    outlet_code: None | str | Unset = UNSET
    """ Mã điểm bán """
    outlet_name: None | str | Unset = UNSET
    """ Tên điểm bán """
    channel_code: None | str | Unset = UNSET
    """ Mã kênh bán """
    outlet_status: OutletDetailDtoOutletStatus | Unset = UNSET
    """ Trạng thái điểm bán """
    gps_lat: float | None | Unset = UNSET
    """ Vĩ độ """
    gps_lng: float | None | Unset = UNSET
    """ Kinh độ """
    address: None | str | Unset = UNSET
    """ Địa chỉ """
    zone_id: None | Unset | UUID = UNSET
    """ Id khu vực """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    visit_frequency: OutletDetailDtoVisitFrequency | Unset = UNSET
    """ Tần suất ghé điểm bán """
    photo_keys: list[str] | None | Unset = UNSET
    """ Khoá các ảnh đã tải lên """
    custom_fields: None | str | Unset = UNSET
    """ Giá trị các trường tuỳ chỉnh, dạng mã trường và giá trị """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    crm_contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    owner_name: None | str | Unset = UNSET
    """ Tên chủ điểm bán """
    owner_phone: None | str | Unset = UNSET
    """ Số điện thoại chủ """
    owner_email: None | str | Unset = UNSET
    """ Email chủ điểm bán """
    tax_code: None | str | Unset = UNSET
    """ Mã số thuế """
    stats: OutletStatsDto | Unset = UNSET
    routes: list[OutletRouteDto] | None | Unset = UNSET
    """ Các tuyến """
    tier: None | str | Unset = UNSET
    """ Hạng """
    rank: None | str | Unset = UNSET
    """ Xếp loại điểm bán: `Standard` hoặc `VIP` """
    photos: list[OutletPhotoDto] | None | Unset = UNSET
    """ Danh sách ảnh """
    tier_history: list[TierHistoryEntryDto] | None | Unset = UNSET
    """ Lịch sử hạng """
    created_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm tạo """
    care_status_id: None | Unset | UUID = UNSET
    """ Id trạng thái chăm sóc điểm bán """
    care_status_name: None | str | Unset = UNSET
    """ Tên trạng thái chăm sóc """
    care_status_color: None | str | Unset = UNSET
    """ Màu trạng thái chăm sóc """





    def to_dict(self) -> dict[str, Any]:
        from ..models.outlet_photo_dto import OutletPhotoDto # noqa: PLC0415
        from ..models.outlet_route_dto import OutletRouteDto # noqa: PLC0415
        from ..models.outlet_stats_dto import OutletStatsDto # noqa: PLC0415
        from ..models.tier_history_entry_dto import TierHistoryEntryDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        outlet_code: None | str | Unset
        if isinstance(self.outlet_code, Unset):
            outlet_code = UNSET
        else:
            outlet_code = self.outlet_code

        outlet_name: None | str | Unset
        if isinstance(self.outlet_name, Unset):
            outlet_name = UNSET
        else:
            outlet_name = self.outlet_name

        channel_code: None | str | Unset
        if isinstance(self.channel_code, Unset):
            channel_code = UNSET
        else:
            channel_code = self.channel_code

        outlet_status: str | Unset = UNSET
        if not isinstance(self.outlet_status, Unset):
            outlet_status = self.outlet_status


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

        zone_id: None | str | Unset
        if isinstance(self.zone_id, Unset):
            zone_id = UNSET
        elif isinstance(self.zone_id, UUID):
            zone_id = str(self.zone_id)
        else:
            zone_id = self.zone_id

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        visit_frequency: str | Unset = UNSET
        if not isinstance(self.visit_frequency, Unset):
            visit_frequency = self.visit_frequency


        photo_keys: list[str] | None | Unset
        if isinstance(self.photo_keys, Unset):
            photo_keys = UNSET
        elif isinstance(self.photo_keys, list):
            photo_keys = self.photo_keys


        else:
            photo_keys = self.photo_keys

        custom_fields: None | str | Unset
        if isinstance(self.custom_fields, Unset):
            custom_fields = UNSET
        else:
            custom_fields = self.custom_fields

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        crm_contact_id: str | Unset = UNSET
        if not isinstance(self.crm_contact_id, Unset):
            crm_contact_id = str(self.crm_contact_id)

        owner_name: None | str | Unset
        if isinstance(self.owner_name, Unset):
            owner_name = UNSET
        else:
            owner_name = self.owner_name

        owner_phone: None | str | Unset
        if isinstance(self.owner_phone, Unset):
            owner_phone = UNSET
        else:
            owner_phone = self.owner_phone

        owner_email: None | str | Unset
        if isinstance(self.owner_email, Unset):
            owner_email = UNSET
        else:
            owner_email = self.owner_email

        tax_code: None | str | Unset
        if isinstance(self.tax_code, Unset):
            tax_code = UNSET
        else:
            tax_code = self.tax_code

        stats: dict[str, Any] | Unset = UNSET
        if not isinstance(self.stats, Unset):
            stats = self.stats.to_dict()

        routes: list[dict[str, Any]] | None | Unset
        if isinstance(self.routes, Unset):
            routes = UNSET
        elif isinstance(self.routes, list):
            routes = []
            for routes_type_0_item_data in self.routes:
                routes_type_0_item = routes_type_0_item_data.to_dict()
                routes.append(routes_type_0_item)


        else:
            routes = self.routes

        tier: None | str | Unset
        if isinstance(self.tier, Unset):
            tier = UNSET
        else:
            tier = self.tier

        rank: None | str | Unset
        if isinstance(self.rank, Unset):
            rank = UNSET
        else:
            rank = self.rank

        photos: list[dict[str, Any]] | None | Unset
        if isinstance(self.photos, Unset):
            photos = UNSET
        elif isinstance(self.photos, list):
            photos = []
            for photos_type_0_item_data in self.photos:
                photos_type_0_item = photos_type_0_item_data.to_dict()
                photos.append(photos_type_0_item)


        else:
            photos = self.photos

        tier_history: list[dict[str, Any]] | None | Unset
        if isinstance(self.tier_history, Unset):
            tier_history = UNSET
        elif isinstance(self.tier_history, list):
            tier_history = []
            for tier_history_type_0_item_data in self.tier_history:
                tier_history_type_0_item = tier_history_type_0_item_data.to_dict()
                tier_history.append(tier_history_type_0_item)


        else:
            tier_history = self.tier_history

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        care_status_id: None | str | Unset
        if isinstance(self.care_status_id, Unset):
            care_status_id = UNSET
        elif isinstance(self.care_status_id, UUID):
            care_status_id = str(self.care_status_id)
        else:
            care_status_id = self.care_status_id

        care_status_name: None | str | Unset
        if isinstance(self.care_status_name, Unset):
            care_status_name = UNSET
        else:
            care_status_name = self.care_status_name

        care_status_color: None | str | Unset
        if isinstance(self.care_status_color, Unset):
            care_status_color = UNSET
        else:
            care_status_color = self.care_status_color


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if outlet_code is not UNSET:
            field_dict["outletCode"] = outlet_code
        if outlet_name is not UNSET:
            field_dict["outletName"] = outlet_name
        if channel_code is not UNSET:
            field_dict["channelCode"] = channel_code
        if outlet_status is not UNSET:
            field_dict["outletStatus"] = outlet_status
        if gps_lat is not UNSET:
            field_dict["gpsLat"] = gps_lat
        if gps_lng is not UNSET:
            field_dict["gpsLng"] = gps_lng
        if address is not UNSET:
            field_dict["address"] = address
        if zone_id is not UNSET:
            field_dict["zoneId"] = zone_id
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if visit_frequency is not UNSET:
            field_dict["visitFrequency"] = visit_frequency
        if photo_keys is not UNSET:
            field_dict["photoKeys"] = photo_keys
        if custom_fields is not UNSET:
            field_dict["customFields"] = custom_fields
        if notes is not UNSET:
            field_dict["notes"] = notes
        if crm_contact_id is not UNSET:
            field_dict["crmContactId"] = crm_contact_id
        if owner_name is not UNSET:
            field_dict["ownerName"] = owner_name
        if owner_phone is not UNSET:
            field_dict["ownerPhone"] = owner_phone
        if owner_email is not UNSET:
            field_dict["ownerEmail"] = owner_email
        if tax_code is not UNSET:
            field_dict["taxCode"] = tax_code
        if stats is not UNSET:
            field_dict["stats"] = stats
        if routes is not UNSET:
            field_dict["routes"] = routes
        if tier is not UNSET:
            field_dict["tier"] = tier
        if rank is not UNSET:
            field_dict["rank"] = rank
        if photos is not UNSET:
            field_dict["photos"] = photos
        if tier_history is not UNSET:
            field_dict["tierHistory"] = tier_history
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if care_status_id is not UNSET:
            field_dict["careStatusId"] = care_status_id
        if care_status_name is not UNSET:
            field_dict["careStatusName"] = care_status_name
        if care_status_color is not UNSET:
            field_dict["careStatusColor"] = care_status_color

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.outlet_photo_dto import OutletPhotoDto # noqa: PLC0415
        from ..models.outlet_route_dto import OutletRouteDto # noqa: PLC0415
        from ..models.outlet_stats_dto import OutletStatsDto # noqa: PLC0415
        from ..models.tier_history_entry_dto import TierHistoryEntryDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_outlet_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outlet_code = _parse_outlet_code(d.pop("outletCode", UNSET))


        def _parse_outlet_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outlet_name = _parse_outlet_name(d.pop("outletName", UNSET))


        def _parse_channel_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel_code = _parse_channel_code(d.pop("channelCode", UNSET))


        _outlet_status = d.pop("outletStatus", UNSET)
        outlet_status: OutletDetailDtoOutletStatus | Unset
        if isinstance(_outlet_status,  Unset):
            outlet_status = UNSET
        else:
            outlet_status = check_outlet_detail_dto_outlet_status(_outlet_status)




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


        def _parse_zone_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                zone_id_type_0 = UUID(data)



                return zone_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        zone_id = _parse_zone_id(d.pop("zoneId", UNSET))


        def _parse_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                branch_id_type_0 = UUID(data)



                return branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        branch_id = _parse_branch_id(d.pop("branchId", UNSET))


        _visit_frequency = d.pop("visitFrequency", UNSET)
        visit_frequency: OutletDetailDtoVisitFrequency | Unset
        if isinstance(_visit_frequency,  Unset):
            visit_frequency = UNSET
        else:
            visit_frequency = check_outlet_detail_dto_visit_frequency(_visit_frequency)




        def _parse_photo_keys(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                photo_keys_type_0 = cast(list[str], data)

                return photo_keys_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        photo_keys = _parse_photo_keys(d.pop("photoKeys", UNSET))


        def _parse_custom_fields(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        custom_fields = _parse_custom_fields(d.pop("customFields", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        _crm_contact_id = d.pop("crmContactId", UNSET)
        crm_contact_id: UUID | Unset
        if isinstance(_crm_contact_id,  Unset):
            crm_contact_id = UNSET
        else:
            crm_contact_id = UUID(_crm_contact_id)




        def _parse_owner_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_name = _parse_owner_name(d.pop("ownerName", UNSET))


        def _parse_owner_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_phone = _parse_owner_phone(d.pop("ownerPhone", UNSET))


        def _parse_owner_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_email = _parse_owner_email(d.pop("ownerEmail", UNSET))


        def _parse_tax_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_code = _parse_tax_code(d.pop("taxCode", UNSET))


        _stats = d.pop("stats", UNSET)
        stats: OutletStatsDto | Unset
        if isinstance(_stats,  Unset):
            stats = UNSET
        else:
            stats = OutletStatsDto.from_dict(_stats)




        def _parse_routes(data: object) -> list[OutletRouteDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                routes_type_0 = []
                _routes_type_0 = data
                for routes_type_0_item_data in (_routes_type_0):
                    routes_type_0_item = OutletRouteDto.from_dict(routes_type_0_item_data)



                    routes_type_0.append(routes_type_0_item)

                return routes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OutletRouteDto] | None | Unset, data)

        routes = _parse_routes(d.pop("routes", UNSET))


        def _parse_tier(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tier = _parse_tier(d.pop("tier", UNSET))


        def _parse_rank(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rank = _parse_rank(d.pop("rank", UNSET))


        def _parse_photos(data: object) -> list[OutletPhotoDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                photos_type_0 = []
                _photos_type_0 = data
                for photos_type_0_item_data in (_photos_type_0):
                    photos_type_0_item = OutletPhotoDto.from_dict(photos_type_0_item_data)



                    photos_type_0.append(photos_type_0_item)

                return photos_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OutletPhotoDto] | None | Unset, data)

        photos = _parse_photos(d.pop("photos", UNSET))


        def _parse_tier_history(data: object) -> list[TierHistoryEntryDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tier_history_type_0 = []
                _tier_history_type_0 = data
                for tier_history_type_0_item_data in (_tier_history_type_0):
                    tier_history_type_0_item = TierHistoryEntryDto.from_dict(tier_history_type_0_item_data)



                    tier_history_type_0.append(tier_history_type_0_item)

                return tier_history_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TierHistoryEntryDto] | None | Unset, data)

        tier_history = _parse_tier_history(d.pop("tierHistory", UNSET))


        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("createdAt", UNSET))


        def _parse_care_status_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                care_status_id_type_0 = UUID(data)



                return care_status_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        care_status_id = _parse_care_status_id(d.pop("careStatusId", UNSET))


        def _parse_care_status_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        care_status_name = _parse_care_status_name(d.pop("careStatusName", UNSET))


        def _parse_care_status_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        care_status_color = _parse_care_status_color(d.pop("careStatusColor", UNSET))


        outlet_detail_dto = cls(
            id=id,
            outlet_code=outlet_code,
            outlet_name=outlet_name,
            channel_code=channel_code,
            outlet_status=outlet_status,
            gps_lat=gps_lat,
            gps_lng=gps_lng,
            address=address,
            zone_id=zone_id,
            branch_id=branch_id,
            visit_frequency=visit_frequency,
            photo_keys=photo_keys,
            custom_fields=custom_fields,
            notes=notes,
            crm_contact_id=crm_contact_id,
            owner_name=owner_name,
            owner_phone=owner_phone,
            owner_email=owner_email,
            tax_code=tax_code,
            stats=stats,
            routes=routes,
            tier=tier,
            rank=rank,
            photos=photos,
            tier_history=tier_history,
            created_at=created_at,
            care_status_id=care_status_id,
            care_status_name=care_status_name,
            care_status_color=care_status_color,
        )

        return outlet_detail_dto

