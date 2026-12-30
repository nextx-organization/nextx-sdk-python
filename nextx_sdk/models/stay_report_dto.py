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
  from ..models.source_stat_dto import SourceStatDto





T = TypeVar("T", bound="StayReportDto")



@_attrs_define
class StayReportDto:
    

    from_: datetime.date | Unset = UNSET
    """ Từ ngày """
    to: datetime.date | Unset = UNSET
    """ Đến ngày """
    room_nights_available: int | Unset = UNSET
    """ Số đêm phòng bán được """
    room_nights_sold: int | Unset = UNSET
    """ Số đêm phòng đã bán """
    occupancy: float | Unset = UNSET
    """ Công suất phòng """
    adr: float | Unset = UNSET
    """ Giá phòng bình quân, VND """
    rev_par: float | Unset = UNSET
    """ Doanh thu trên mỗi phòng bán được, VND """
    room_revenue: float | Unset = UNSET
    """ Doanh thu tiền phòng, VND """
    other_revenue: float | Unset = UNSET
    """ Doanh thu khác, VND """
    payments: float | Unset = UNSET
    """ Tiền đã thu, VND """
    by_source: list[SourceStatDto] | None | Unset = UNSET
    """ Số liệu theo nguồn """
    arrivals: int | Unset = UNSET
    """ Số lượt nhận phòng """
    cancellations: int | Unset = UNSET
    """ Số lượt huỷ """
    no_shows: int | Unset = UNSET
    """ Số lượt không đến """
    room_nights_occupied: int | Unset = UNSET
    """ Số đêm phòng có khách """





    def to_dict(self) -> dict[str, Any]:
        from ..models.source_stat_dto import SourceStatDto # noqa: PLC0415
        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_.isoformat()

        to: str | Unset = UNSET
        if not isinstance(self.to, Unset):
            to = self.to.isoformat()

        room_nights_available = self.room_nights_available

        room_nights_sold = self.room_nights_sold

        occupancy = self.occupancy

        adr = self.adr

        rev_par = self.rev_par

        room_revenue = self.room_revenue

        other_revenue = self.other_revenue

        payments = self.payments

        by_source: list[dict[str, Any]] | None | Unset
        if isinstance(self.by_source, Unset):
            by_source = UNSET
        elif isinstance(self.by_source, list):
            by_source = []
            for by_source_type_0_item_data in self.by_source:
                by_source_type_0_item = by_source_type_0_item_data.to_dict()
                by_source.append(by_source_type_0_item)


        else:
            by_source = self.by_source

        arrivals = self.arrivals

        cancellations = self.cancellations

        no_shows = self.no_shows

        room_nights_occupied = self.room_nights_occupied


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if room_nights_available is not UNSET:
            field_dict["roomNightsAvailable"] = room_nights_available
        if room_nights_sold is not UNSET:
            field_dict["roomNightsSold"] = room_nights_sold
        if occupancy is not UNSET:
            field_dict["occupancy"] = occupancy
        if adr is not UNSET:
            field_dict["adr"] = adr
        if rev_par is not UNSET:
            field_dict["revPar"] = rev_par
        if room_revenue is not UNSET:
            field_dict["roomRevenue"] = room_revenue
        if other_revenue is not UNSET:
            field_dict["otherRevenue"] = other_revenue
        if payments is not UNSET:
            field_dict["payments"] = payments
        if by_source is not UNSET:
            field_dict["bySource"] = by_source
        if arrivals is not UNSET:
            field_dict["arrivals"] = arrivals
        if cancellations is not UNSET:
            field_dict["cancellations"] = cancellations
        if no_shows is not UNSET:
            field_dict["noShows"] = no_shows
        if room_nights_occupied is not UNSET:
            field_dict["roomNightsOccupied"] = room_nights_occupied

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.source_stat_dto import SourceStatDto # noqa: PLC0415
        d = dict(src_dict)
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




        room_nights_available = d.pop("roomNightsAvailable", UNSET)

        room_nights_sold = d.pop("roomNightsSold", UNSET)

        occupancy = d.pop("occupancy", UNSET)

        adr = d.pop("adr", UNSET)

        rev_par = d.pop("revPar", UNSET)

        room_revenue = d.pop("roomRevenue", UNSET)

        other_revenue = d.pop("otherRevenue", UNSET)

        payments = d.pop("payments", UNSET)

        def _parse_by_source(data: object) -> list[SourceStatDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                by_source_type_0 = []
                _by_source_type_0 = data
                for by_source_type_0_item_data in (_by_source_type_0):
                    by_source_type_0_item = SourceStatDto.from_dict(by_source_type_0_item_data)



                    by_source_type_0.append(by_source_type_0_item)

                return by_source_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SourceStatDto] | None | Unset, data)

        by_source = _parse_by_source(d.pop("bySource", UNSET))


        arrivals = d.pop("arrivals", UNSET)

        cancellations = d.pop("cancellations", UNSET)

        no_shows = d.pop("noShows", UNSET)

        room_nights_occupied = d.pop("roomNightsOccupied", UNSET)

        stay_report_dto = cls(
            from_=from_,
            to=to,
            room_nights_available=room_nights_available,
            room_nights_sold=room_nights_sold,
            occupancy=occupancy,
            adr=adr,
            rev_par=rev_par,
            room_revenue=room_revenue,
            other_revenue=other_revenue,
            payments=payments,
            by_source=by_source,
            arrivals=arrivals,
            cancellations=cancellations,
            no_shows=no_shows,
            room_nights_occupied=room_nights_occupied,
        )

        return stay_report_dto

