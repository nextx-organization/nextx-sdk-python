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
  from ..models.service_due_dto import ServiceDueDto





T = TypeVar("T", bound="VehicleDto")



@_attrs_define
class VehicleDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    kind: None | str | Unset = UNSET
    """ Loại xe: `car` ô tô, `motorbike` xe máy """
    plate: None | str | Unset = UNSET
    """ Biển số """
    vin: None | str | Unset = UNSET
    """ Số khung """
    engine_no: None | str | Unset = UNSET
    """ Số máy """
    title: None | str | Unset = UNSET
    """ Tên xe """
    make: None | str | Unset = UNSET
    """ Hãng xe """
    model: None | str | Unset = UNSET
    """ Dòng xe """
    trim: None | str | Unset = UNSET
    """ Phiên bản xe """
    model_year: int | None | Unset = UNSET
    """ Năm sản xuất """
    color: None | str | Unset = UNSET
    """ Màu hiển thị """
    fuel: None | str | Unset = UNSET
    """ Loại nhiên liệu """
    gearbox: None | str | Unset = UNSET
    """ Loại hộp số """
    owner_contact_id: None | Unset | UUID = UNSET
    """ Id khách đứng tên trong CRM """
    owner_name: None | str | Unset = UNSET
    """ Tên chủ xe """
    owner_phone: None | str | Unset = UNSET
    """ Số điện thoại chủ """
    last_km: int | None | Unset = UNSET
    """ Số km gần nhất """
    last_km_at: datetime.datetime | None | Unset = UNSET
    """ Lần đọc km gần nhất """
    dues: list[ServiceDueDto] | None | Unset = UNSET
    """ Các hạng mục tới hạn làm """





    def to_dict(self) -> dict[str, Any]:
        from ..models.service_due_dto import ServiceDueDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        kind: None | str | Unset
        if isinstance(self.kind, Unset):
            kind = UNSET
        else:
            kind = self.kind

        plate: None | str | Unset
        if isinstance(self.plate, Unset):
            plate = UNSET
        else:
            plate = self.plate

        vin: None | str | Unset
        if isinstance(self.vin, Unset):
            vin = UNSET
        else:
            vin = self.vin

        engine_no: None | str | Unset
        if isinstance(self.engine_no, Unset):
            engine_no = UNSET
        else:
            engine_no = self.engine_no

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        make: None | str | Unset
        if isinstance(self.make, Unset):
            make = UNSET
        else:
            make = self.make

        model: None | str | Unset
        if isinstance(self.model, Unset):
            model = UNSET
        else:
            model = self.model

        trim: None | str | Unset
        if isinstance(self.trim, Unset):
            trim = UNSET
        else:
            trim = self.trim

        model_year: int | None | Unset
        if isinstance(self.model_year, Unset):
            model_year = UNSET
        else:
            model_year = self.model_year

        color: None | str | Unset
        if isinstance(self.color, Unset):
            color = UNSET
        else:
            color = self.color

        fuel: None | str | Unset
        if isinstance(self.fuel, Unset):
            fuel = UNSET
        else:
            fuel = self.fuel

        gearbox: None | str | Unset
        if isinstance(self.gearbox, Unset):
            gearbox = UNSET
        else:
            gearbox = self.gearbox

        owner_contact_id: None | str | Unset
        if isinstance(self.owner_contact_id, Unset):
            owner_contact_id = UNSET
        elif isinstance(self.owner_contact_id, UUID):
            owner_contact_id = str(self.owner_contact_id)
        else:
            owner_contact_id = self.owner_contact_id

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

        last_km: int | None | Unset
        if isinstance(self.last_km, Unset):
            last_km = UNSET
        else:
            last_km = self.last_km

        last_km_at: None | str | Unset
        if isinstance(self.last_km_at, Unset):
            last_km_at = UNSET
        elif isinstance(self.last_km_at, datetime.datetime):
            last_km_at = self.last_km_at.isoformat()
        else:
            last_km_at = self.last_km_at

        dues: list[dict[str, Any]] | None | Unset
        if isinstance(self.dues, Unset):
            dues = UNSET
        elif isinstance(self.dues, list):
            dues = []
            for dues_type_0_item_data in self.dues:
                dues_type_0_item = dues_type_0_item_data.to_dict()
                dues.append(dues_type_0_item)


        else:
            dues = self.dues


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if plate is not UNSET:
            field_dict["plate"] = plate
        if vin is not UNSET:
            field_dict["vin"] = vin
        if engine_no is not UNSET:
            field_dict["engineNo"] = engine_no
        if title is not UNSET:
            field_dict["title"] = title
        if make is not UNSET:
            field_dict["make"] = make
        if model is not UNSET:
            field_dict["model"] = model
        if trim is not UNSET:
            field_dict["trim"] = trim
        if model_year is not UNSET:
            field_dict["modelYear"] = model_year
        if color is not UNSET:
            field_dict["color"] = color
        if fuel is not UNSET:
            field_dict["fuel"] = fuel
        if gearbox is not UNSET:
            field_dict["gearbox"] = gearbox
        if owner_contact_id is not UNSET:
            field_dict["ownerContactId"] = owner_contact_id
        if owner_name is not UNSET:
            field_dict["ownerName"] = owner_name
        if owner_phone is not UNSET:
            field_dict["ownerPhone"] = owner_phone
        if last_km is not UNSET:
            field_dict["lastKm"] = last_km
        if last_km_at is not UNSET:
            field_dict["lastKmAt"] = last_km_at
        if dues is not UNSET:
            field_dict["dues"] = dues

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_due_dto import ServiceDueDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        kind = _parse_kind(d.pop("kind", UNSET))


        def _parse_plate(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        plate = _parse_plate(d.pop("plate", UNSET))


        def _parse_vin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vin = _parse_vin(d.pop("vin", UNSET))


        def _parse_engine_no(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        engine_no = _parse_engine_no(d.pop("engineNo", UNSET))


        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))


        def _parse_make(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        make = _parse_make(d.pop("make", UNSET))


        def _parse_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model = _parse_model(d.pop("model", UNSET))


        def _parse_trim(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trim = _parse_trim(d.pop("trim", UNSET))


        def _parse_model_year(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        model_year = _parse_model_year(d.pop("modelYear", UNSET))


        def _parse_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        color = _parse_color(d.pop("color", UNSET))


        def _parse_fuel(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fuel = _parse_fuel(d.pop("fuel", UNSET))


        def _parse_gearbox(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gearbox = _parse_gearbox(d.pop("gearbox", UNSET))


        def _parse_owner_contact_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                owner_contact_id_type_0 = UUID(data)



                return owner_contact_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        owner_contact_id = _parse_owner_contact_id(d.pop("ownerContactId", UNSET))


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


        def _parse_last_km(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        last_km = _parse_last_km(d.pop("lastKm", UNSET))


        def _parse_last_km_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_km_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_km_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_km_at = _parse_last_km_at(d.pop("lastKmAt", UNSET))


        def _parse_dues(data: object) -> list[ServiceDueDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                dues_type_0 = []
                _dues_type_0 = data
                for dues_type_0_item_data in (_dues_type_0):
                    dues_type_0_item = ServiceDueDto.from_dict(dues_type_0_item_data)



                    dues_type_0.append(dues_type_0_item)

                return dues_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ServiceDueDto] | None | Unset, data)

        dues = _parse_dues(d.pop("dues", UNSET))


        vehicle_dto = cls(
            id=id,
            kind=kind,
            plate=plate,
            vin=vin,
            engine_no=engine_no,
            title=title,
            make=make,
            model=model,
            trim=trim,
            model_year=model_year,
            color=color,
            fuel=fuel,
            gearbox=gearbox,
            owner_contact_id=owner_contact_id,
            owner_name=owner_name,
            owner_phone=owner_phone,
            last_km=last_km,
            last_km_at=last_km_at,
            dues=dues,
        )

        return vehicle_dto

