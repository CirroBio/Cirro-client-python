from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.row_key_values import RowKeyValues


T = TypeVar("T", bound="RowKey")


@_attrs_define
class RowKey:
    """
    Attributes:
        values (RowKeyValues): Key column name and value, for exactly the request's key columns. A row is deleted when,
            in every key column, its cell equals the key's value. Values can't be null, so a row whose key cell is empty
            isn't matched. Values convert to the column's type, as on insert. Example: {'sample_id': 'S1', 'visit': 1}.
    """

    values: RowKeyValues
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        values = self.values.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "values": values,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.row_key_values import RowKeyValues

        d = dict(src_dict)
        values = RowKeyValues.from_dict(d.pop("values"))

        row_key = cls(
            values=values,
        )

        row_key.additional_properties = d
        return row_key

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
