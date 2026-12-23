from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.share_item_type import ShareItemType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dataset_condition import DatasetCondition


T = TypeVar("T", bound="ShareInput")


@_attrs_define
class ShareInput:
    """
    Attributes:
        name (str):
        description (str):
        classification_ids (list[str]): Data classification IDs for the share
        conditions (list[DatasetCondition]): The conditions under which the dataset is shared
        keywords (list[str] | Unset): Search keywords for the share
        shared_project_ids (list[str] | Unset): The project IDs that can access this share
        is_view_restricted (bool | Unset): Whether files within the share are restricted from viewing or downloading.
            Sheets in the share stay readable. Default: False.
        item_types (list[ShareItemType] | None | Unset): What the share's conditions select. Omitted means datasets
            only; required to update a share that includes sheets.
    """

    name: str
    description: str
    classification_ids: list[str]
    conditions: list[DatasetCondition]
    keywords: list[str] | Unset = UNSET
    shared_project_ids: list[str] | Unset = UNSET
    is_view_restricted: bool | Unset = False
    item_types: list[ShareItemType] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        classification_ids = self.classification_ids

        conditions = []
        for conditions_item_data in self.conditions:
            conditions_item = conditions_item_data.to_dict()
            conditions.append(conditions_item)

        keywords: list[str] | Unset = UNSET
        if not isinstance(self.keywords, Unset):
            keywords = self.keywords

        shared_project_ids: list[str] | Unset = UNSET
        if not isinstance(self.shared_project_ids, Unset):
            shared_project_ids = self.shared_project_ids

        is_view_restricted = self.is_view_restricted

        item_types: list[str] | None | Unset
        if isinstance(self.item_types, Unset):
            item_types = UNSET
        elif isinstance(self.item_types, list):
            item_types = []
            for item_types_type_0_item_data in self.item_types:
                item_types_type_0_item = item_types_type_0_item_data.value
                item_types.append(item_types_type_0_item)

        else:
            item_types = self.item_types

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "description": description,
                "classificationIds": classification_ids,
                "conditions": conditions,
            }
        )
        if keywords is not UNSET:
            field_dict["keywords"] = keywords
        if shared_project_ids is not UNSET:
            field_dict["sharedProjectIds"] = shared_project_ids
        if is_view_restricted is not UNSET:
            field_dict["isViewRestricted"] = is_view_restricted
        if item_types is not UNSET:
            field_dict["itemTypes"] = item_types

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dataset_condition import DatasetCondition

        d = dict(src_dict)
        name = d.pop("name")

        description = d.pop("description")

        classification_ids = cast(list[str], d.pop("classificationIds"))

        conditions = []
        _conditions = d.pop("conditions")
        for conditions_item_data in _conditions:
            conditions_item = DatasetCondition.from_dict(conditions_item_data)

            conditions.append(conditions_item)

        keywords = cast(list[str], d.pop("keywords", UNSET))

        shared_project_ids = cast(list[str], d.pop("sharedProjectIds", UNSET))

        is_view_restricted = d.pop("isViewRestricted", UNSET)

        def _parse_item_types(data: object) -> list[ShareItemType] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                item_types_type_0 = []
                _item_types_type_0 = data
                for item_types_type_0_item_data in _item_types_type_0:
                    item_types_type_0_item = ShareItemType(item_types_type_0_item_data)

                    item_types_type_0.append(item_types_type_0_item)

                return item_types_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ShareItemType] | None | Unset, data)

        item_types = _parse_item_types(d.pop("itemTypes", UNSET))

        share_input = cls(
            name=name,
            description=description,
            classification_ids=classification_ids,
            conditions=conditions,
            keywords=keywords,
            shared_project_ids=shared_project_ids,
            is_view_restricted=is_view_restricted,
            item_types=item_types,
        )

        share_input.additional_properties = d
        return share_input

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
