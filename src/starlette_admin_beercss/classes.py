"""The class map: where Material Design wants another button than Tabler's.

A plain `.btn` is the outlined button, `.btn-primary` the filled one, `.btn-ghost` the text button, and `.btn-icon` a
round one.
"""

from __future__ import annotations

from starlette_admin.theme import ClassMap


class BeerCssClasses(ClassMap):
    classes = {
        # One filled button per form. "Cancel" does not destroy anything, so it is not red.
        "form.cancel_button": "btn btn-ghost",
        "form.save_button": "btn btn-primary",
        "list.create_button": "btn btn-primary",
        "action.row_item_delete": "btn btn-outline-danger",
        "action.row_kebab_toggle": "btn btn-icon btn-sm btn-ghost",
        "action.modal_cancel_button": "btn btn-ghost",
        "inline.add_row_button": "btn btn-sm",
        "inline.delete_button": "btn btn-sm btn-ghost-danger",
        "filter.remove_button": "btn btn-sm btn-icon btn-ghost",
        "filter.reset_button": "btn btn-sm btn-ghost",
        "list.columns_reset_button": "btn btn-sm btn-ghost",
        "field.copy_button": "btn btn-sm btn-icon btn-ghost",
        "import.back_button": "btn btn-ghost",
        "modal.base": "modal fade",
    }
