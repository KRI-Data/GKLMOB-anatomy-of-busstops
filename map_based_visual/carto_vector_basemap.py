"""CARTO Positron basemap for folium maps, in vector format so no API key is needed."""

from folium.elements import JSCSSMixin, MacroElement
from jinja2 import Template


class CartoVectorBasemap(JSCSSMixin, MacroElement):
    """Add CARTO's Positron vector basemap to a folium map.

    Folium only supports raster tiles, so the
    vector style is drawn with MapLibre GL through its Leaflet plugin.
    """

    _template = Template("""
        {% macro script(this, kwargs) %}
            {{ this._parent.get_name() }}.setMaxZoom(20);
            L.maplibreGL({
                style: "https://basemaps.cartocdn.com/gl/positron-gl-style/style.json",
                attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors &copy; <a href="https://carto.com/attributions">CARTO</a>'
            }).addTo({{ this._parent.get_name() }});
        {% endmacro %}
    """)

    # The Leaflet plugin needs MapLibre's script-tag build, which v6 no longer ships.
    default_js = [
        ("maplibre_gl_js", "https://cdn.jsdelivr.net/npm/maplibre-gl@5.24.2/dist/maplibre-gl.js"),
        ("maplibre_gl_leaflet_js", "https://cdn.jsdelivr.net/npm/@maplibre/maplibre-gl-leaflet@0.1.4/leaflet-maplibre-gl.js"),
    ]
    default_css = [
        ("maplibre_gl_css", "https://cdn.jsdelivr.net/npm/maplibre-gl@5.24.2/dist/maplibre-gl.css"),
    ]
