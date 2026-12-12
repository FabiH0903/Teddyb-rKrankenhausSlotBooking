from django.utils.translation import gettext_lazy as _

from ..models import Helper


def setup_study_fields(form, event):
    """Remove or require the study fields depending on the event settings."""
    if not event.ask_study:
        form.fields.pop("study_program", None)
        form.fields.pop("matriculation_number", None)
    elif "study_program" in form.fields:
        form.fields["study_program"].required = True


def clean_study_fields(form):
    """The matriculation number is required for students, but not for apprentices."""
    if "study_program" not in form.fields or "matriculation_number" not in form.fields:
        return

    program = form.cleaned_data.get("study_program")
    number = (form.cleaned_data.get("matriculation_number") or "").strip()

    if program and program not in Helper.STUDY_PROGRAMS_WITHOUT_MATRICULATION and not number:
        form.add_error("matriculation_number", _("Please enter your matriculation number."))

    form.cleaned_data["matriculation_number"] = number
