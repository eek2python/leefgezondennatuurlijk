"""Gestructureerde vergelijkingskolommen en -rijen voor PFAS-vrije airfryers."""


def _clean_text(value):
    if value is None:
        return "Niet vermeld"
    text = str(value).strip()
    return text if text else "Niet vermeld"


def _format_program_count(value):
    if value is None or value == "":
        return "Niet vermeld"
    return str(value).strip()


def _format_dishwasher_parts(value):
    if value is None:
        return "Niet vermeld"
    if isinstance(value, (list, tuple)):
        if len(value) == 0:
            return "Niet vaatwasserbestendig"
        cleaned = [str(item).strip() for item in value if item is not None and str(item).strip()]
        return ", ".join(cleaned) if cleaned else "Niet vermeld"
    return _clean_text(value)


def get_airfryer_comparison_columns(selected_format):
    """Geef de geordende kolomdefinities voor de geselecteerde airfryercategorie."""
    columns = [
        {"key": "capacity", "label": "Inhoud", "class": "col-capacity"},
        {"key": "container", "label": "Mand / schaal", "class": "col-spec"},
        {"key": "crisp_plate", "label": "Crispplaat", "class": "col-spec"},
        {"key": "temperature_range", "label": "Temperatuur", "class": "col-temp"},
        {"key": "program_count", "label": "Programma’s", "class": "col-numeric"},
    ]
    if selected_format == "dual":
        columns.extend([
            {"key": "zone_layout", "label": "Kookzone-indeling", "class": "col-spec"},
            {"key": "zone_functions", "label": "Zonefuncties", "class": "col-spec"},
        ])
    columns.append({"key": "dishwasher_safe_parts", "label": "Vaatwasser", "class": "col-dishwasher"})
    return columns


def build_airfryer_comparison_rows(products, selected_format):
    """Bouw gestructureerde tabelrijen rechtstreeks uit product['comparison'].

    Behoudt de bestaande rankingvolgorde en verzint geen ontbrekende gegevens.
    """
    is_dual = selected_format == "dual"
    rows = []
    for product in products:
        comp = product.get("comparison") or {}
        row = {
            "product": product,
            "capacity": _clean_text(comp.get("capacity")),
            "container": _clean_text(comp.get("container")),
            "crisp_plate": _clean_text(comp.get("crisp_plate")),
            "temperature_range": _clean_text(comp.get("temperature_range")),
            "program_count": _format_program_count(comp.get("program_count")),
            "dishwasher_safe_parts": _format_dishwasher_parts(comp.get("dishwasher_safe_parts")),
            "price_range": _clean_text(product.get("display_price_range")),
            "rating": product.get("rating"),
            "rating_class": product.get("rating_class"),
            "rating_display": product.get("rating_display"),
            "resolved_link": product.get("resolved_link"),
            "availability_label": product.get("availability_label"),
        }
        if is_dual:
            row["zone_layout"] = _clean_text(comp.get("zone_layout"))
            row["zone_functions"] = _clean_text(comp.get("zone_functions"))
        rows.append(row)
    return rows
