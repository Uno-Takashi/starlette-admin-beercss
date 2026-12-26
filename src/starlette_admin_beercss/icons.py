"""Material Symbols for the vocabulary of starlette-admin.

Core draws icons as `<i class="...">`, so `css/vendor/symbols.min.css` has a class for each name. FontAwesome is linked
as well: applications name its classes in `ModelView.icon`, and core does so for files. The browser only loads its
fonts when a glyph is used.
"""

from __future__ import annotations

from starlette.requests import Request
from starlette_admin.helpers import static_url
from starlette_admin.theme import CoreIcons

from . import __version__

SYMBOLS = {
    "list.new": "add",
    "list.search": "search",
    "list.filter": "filter_list",
    "list.columns": "view_column",
    "list.import": "upload",
    "list.export": "download",
    "list.row_actions": "more_vert",
    "default_actions.view": "visibility",
    "default_actions.edit": "edit",
    "default_actions.delete": "delete",
    "pagination.prev": "chevron_left",
    "pagination.next": "chevron_right",
    "sort.none": "unfold_more",
    "sort.asc": "arrow_upward",
    "sort.desc": "arrow_downward",
    "auth.logout": "logout",
    "nav.language": "translate",
    "nav.world": "public",
    "nav.user": "person",
    # Of starlette-admin after 1.0.5
    "nav.sidebar_toggle": "menu_open",
    "nav.item_fallback": "radio_button_unchecked",
    "flash.success": "check_circle",
    "flash.warning": "warning",
    "flash.error": "error",
    "flash.info": "info",
    "action.close": "close",
    "action.copy": "content_copy",
    "action.copy_done": "check",
    "field.boolean_true": "check_circle",
    "field.boolean_false": "cancel",
    "list_field.add": "add",
    "inline.add_row": "add",
    "inline.delete_row": "delete",
    "inline_edit.save": "check",
    "inline_edit.cancel": "close",
    "panel.collapse_toggle": "expand_more",
    "filter.remove_chip": "close",
    "filter_builder.add_condition": "add",
    "filter_builder.add_group": "library_add",
    "filter_builder.remove": "delete",
    "import.preview": "visibility",
    "form.cancel": "close",
    "form.save": "save",
    # Only in the templates of this theme
    "nav.toggle": "menu",
    "nav.scheme_light": "light_mode",
    "nav.scheme_dark": "dark_mode",
    "nav.scheme_auto": "computer",
    "auth.password_show": "visibility",
    "auth.password_hide": "visibility_off",
}


class BeerCssIcons(CoreIcons):
    icons = {**CoreIcons.icons, **{name: f"symbol symbol-{symbol}" for name, symbol in SYMBOLS.items()}}

    def css_links(self, request: Request) -> list[str]:
        return [
            *super().css_links(request),
            static_url(request, "starlette_admin_beercss/css/vendor/symbols.min.css", v=__version__),
        ]
