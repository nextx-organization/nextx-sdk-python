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
  from ..models.class_instructor_dto import ClassInstructorDto
  from ..models.class_time_slot_dto import ClassTimeSlotDto





T = TypeVar("T", bound="GymClassDto")



@_attrs_define
class GymClassDto:
    

    id: UUID
    """ Id bản ghi """
    name: None | str
    """ Tên """
    duration_minutes: int
    """ Thời lượng, phút """
    max_capacity: int
    """ Số chỗ tối đa """
    is_active: bool
    """ Đang dùng """
    class_category_id: UUID
    """ Id nhóm lớp """
    category_name: None | str
    """ Tên danh mục """
    category_color: None | str
    """ Màu của nhóm """
    start_date: datetime.date
    """ Ngày bắt đầu """
    end_date: datetime.date
    """ Ngày kết thúc """
    time_slots: list[ClassTimeSlotDto] | None
    """ Các khung giờ """
    instructors: list[ClassInstructorDto] | None
    """ Các huấn luyện viên """
    package_ids: list[UUID] | None
    """ Id các gói """
    package_names: list[str] | None
    """ Tên các gói """
    description: None | str | Unset = UNSET
    """ Mô tả """
    image_url: None | str | Unset = UNSET
    """ Đường dẫn ảnh """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    branch_name: None | str | Unset = UNSET
    """ Tên chi nhánh """
    booking_open_days_before: int | None | Unset = UNSET
    """ Mở đặt trước ngày học, ngày """
    booking_close_hours_before: int | None | Unset = UNSET
    """ Ngừng nhận đặt trước giờ học, giờ """





    def to_dict(self) -> dict[str, Any]:
        from ..models.class_instructor_dto import ClassInstructorDto # noqa: PLC0415
        from ..models.class_time_slot_dto import ClassTimeSlotDto # noqa: PLC0415
        id = str(self.id)

        name: None | str
        name = self.name

        duration_minutes = self.duration_minutes

        max_capacity = self.max_capacity

        is_active = self.is_active

        class_category_id = str(self.class_category_id)

        category_name: None | str
        category_name = self.category_name

        category_color: None | str
        category_color = self.category_color

        start_date = self.start_date.isoformat()

        end_date = self.end_date.isoformat()

        time_slots: list[dict[str, Any]] | None
        if isinstance(self.time_slots, list):
            time_slots = []
            for time_slots_type_0_item_data in self.time_slots:
                time_slots_type_0_item = time_slots_type_0_item_data.to_dict()
                time_slots.append(time_slots_type_0_item)


        else:
            time_slots = self.time_slots

        instructors: list[dict[str, Any]] | None
        if isinstance(self.instructors, list):
            instructors = []
            for instructors_type_0_item_data in self.instructors:
                instructors_type_0_item = instructors_type_0_item_data.to_dict()
                instructors.append(instructors_type_0_item)


        else:
            instructors = self.instructors

        package_ids: list[str] | None
        if isinstance(self.package_ids, list):
            package_ids = []
            for package_ids_type_0_item_data in self.package_ids:
                package_ids_type_0_item = str(package_ids_type_0_item_data)
                package_ids.append(package_ids_type_0_item)


        else:
            package_ids = self.package_ids

        package_names: list[str] | None
        if isinstance(self.package_names, list):
            package_names = self.package_names


        else:
            package_names = self.package_names

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        image_url: None | str | Unset
        if isinstance(self.image_url, Unset):
            image_url = UNSET
        else:
            image_url = self.image_url

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        branch_name: None | str | Unset
        if isinstance(self.branch_name, Unset):
            branch_name = UNSET
        else:
            branch_name = self.branch_name

        booking_open_days_before: int | None | Unset
        if isinstance(self.booking_open_days_before, Unset):
            booking_open_days_before = UNSET
        else:
            booking_open_days_before = self.booking_open_days_before

        booking_close_hours_before: int | None | Unset
        if isinstance(self.booking_close_hours_before, Unset):
            booking_close_hours_before = UNSET
        else:
            booking_close_hours_before = self.booking_close_hours_before


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "name": name,
            "durationMinutes": duration_minutes,
            "maxCapacity": max_capacity,
            "isActive": is_active,
            "classCategoryId": class_category_id,
            "categoryName": category_name,
            "categoryColor": category_color,
            "startDate": start_date,
            "endDate": end_date,
            "timeSlots": time_slots,
            "instructors": instructors,
            "packageIds": package_ids,
            "packageNames": package_names,
        })
        if description is not UNSET:
            field_dict["description"] = description
        if image_url is not UNSET:
            field_dict["imageUrl"] = image_url
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if branch_name is not UNSET:
            field_dict["branchName"] = branch_name
        if booking_open_days_before is not UNSET:
            field_dict["bookingOpenDaysBefore"] = booking_open_days_before
        if booking_close_hours_before is not UNSET:
            field_dict["bookingCloseHoursBefore"] = booking_close_hours_before

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.class_instructor_dto import ClassInstructorDto # noqa: PLC0415
        from ..models.class_time_slot_dto import ClassTimeSlotDto # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        duration_minutes = d.pop("durationMinutes")

        max_capacity = d.pop("maxCapacity")

        is_active = d.pop("isActive")

        class_category_id = UUID(d.pop("classCategoryId"))




        def _parse_category_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        category_name = _parse_category_name(d.pop("categoryName"))


        def _parse_category_color(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        category_color = _parse_category_color(d.pop("categoryColor"))


        start_date = datetime.date.fromisoformat(d.pop("startDate"))




        end_date = datetime.date.fromisoformat(d.pop("endDate"))




        def _parse_time_slots(data: object) -> list[ClassTimeSlotDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                time_slots_type_0 = []
                _time_slots_type_0 = data
                for time_slots_type_0_item_data in (_time_slots_type_0):
                    time_slots_type_0_item = ClassTimeSlotDto.from_dict(time_slots_type_0_item_data)



                    time_slots_type_0.append(time_slots_type_0_item)

                return time_slots_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ClassTimeSlotDto] | None, data)

        time_slots = _parse_time_slots(d.pop("timeSlots"))


        def _parse_instructors(data: object) -> list[ClassInstructorDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                instructors_type_0 = []
                _instructors_type_0 = data
                for instructors_type_0_item_data in (_instructors_type_0):
                    instructors_type_0_item = ClassInstructorDto.from_dict(instructors_type_0_item_data)



                    instructors_type_0.append(instructors_type_0_item)

                return instructors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ClassInstructorDto] | None, data)

        instructors = _parse_instructors(d.pop("instructors"))


        def _parse_package_ids(data: object) -> list[UUID] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                package_ids_type_0 = []
                _package_ids_type_0 = data
                for package_ids_type_0_item_data in (_package_ids_type_0):
                    package_ids_type_0_item = UUID(package_ids_type_0_item_data)



                    package_ids_type_0.append(package_ids_type_0_item)

                return package_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None, data)

        package_ids = _parse_package_ids(d.pop("packageIds"))


        def _parse_package_names(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                package_names_type_0 = cast(list[str], data)

                return package_names_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        package_names = _parse_package_names(d.pop("packageNames"))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_image_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_url = _parse_image_url(d.pop("imageUrl", UNSET))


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


        def _parse_branch_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_name = _parse_branch_name(d.pop("branchName", UNSET))


        def _parse_booking_open_days_before(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        booking_open_days_before = _parse_booking_open_days_before(d.pop("bookingOpenDaysBefore", UNSET))


        def _parse_booking_close_hours_before(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        booking_close_hours_before = _parse_booking_close_hours_before(d.pop("bookingCloseHoursBefore", UNSET))


        gym_class_dto = cls(
            id=id,
            name=name,
            duration_minutes=duration_minutes,
            max_capacity=max_capacity,
            is_active=is_active,
            class_category_id=class_category_id,
            category_name=category_name,
            category_color=category_color,
            start_date=start_date,
            end_date=end_date,
            time_slots=time_slots,
            instructors=instructors,
            package_ids=package_ids,
            package_names=package_names,
            description=description,
            image_url=image_url,
            branch_id=branch_id,
            branch_name=branch_name,
            booking_open_days_before=booking_open_days_before,
            booking_close_hours_before=booking_close_hours_before,
        )

        return gym_class_dto

