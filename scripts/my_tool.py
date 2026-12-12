import arcpy


def get_crs_name(epsg: int) -> str:
    """Get the ESRI name for the coordinate reference
    system (spatial reference) with the EPSG code.

    Args:
        epsg: a valid epsg code.

    Returns:
        The ESRI name for the crs.
    """
    if epsg < 1024 or 32766 < epsg:
        raise ValueError("invalid EPSG code")
    sr = arcpy.SpatialReference(epsg)
    return sr.name
