"""Doc cay danh muc tu JSON va in bao cao."""

import json

from danh_muc import category_report


JULY_JSON = """
{
  "name": "Tháng 7",
  "items": [
    {
      "name": "Ăn uống",
      "items": [
        180000,
        {
          "name": "Cà phê",
          "items": [50000, 45000, -15000]
        }
      ]
    },
    {
      "name": "Di chuyển",
      "items": [
        {
          "name": "Xe buýt",
          "items": [8000, 8000, 8000]
        }
      ]
    },
    {
      "name": "Mua sắm",
      "items": []
    }
  ]
}
"""


def convert_category(data):
    """Doi object JSON name/items thanh tuple ten/list, de quy qua cac danh muc con."""
    items = []
    for item in data["items"]:
        if isinstance(item, dict):
            items.append(convert_category(item))
        else:
            items.append(item)
    return data["name"], items


if __name__ == "__main__":
    july_data = json.loads(JULY_JSON)
    july_category = convert_category(july_data)
    print(category_report(july_category))
