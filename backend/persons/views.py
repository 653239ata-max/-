from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import VeteranForm
from .models import (
    SupportStatus,
    SupportType,
    Veteran,
    VeteranDocument,
    VeteranStatus,
)


def dashboard(request):
    context = {
        "total_persons": Veteran.objects.filter(
            is_archived=False
        ).count(),
        "military_count": Veteran.objects.filter(
            veteran_status=VeteranStatus.MILITARY,
            is_archived=False,
        ).count(),
        "veteran_count": Veteran.objects.filter(
            veteran_status=VeteranStatus.VETERAN,
            is_archived=False,
        ).count(),
        "support_count": Veteran.objects.filter(
            support_status=SupportStatus.IN_PROGRESS,
            is_archived=False,
        ).count(),
        "documents_count": VeteranDocument.objects.count(),
        "recent_persons": Veteran.objects.filter(
            is_archived=False
        ).order_by("-created_at")[:10],
    }

    return render(
        request,
        "dashboard.html",
        context,
    )


def persons_list(request):
    query = request.GET.get("q", "").strip()

    persons = Veteran.objects.filter(
        is_archived=False
    )

    if query:
        persons = persons.filter(
            Q(vis_number__icontains=query)
            | Q(full_name__icontains=query)
            | Q(phone__icontains=query)
        )

    persons = persons.order_by("full_name")

    context = {
        "persons": persons,
        "query": query,
    }

    return render(
        request,
        "persons_list.html",
        context,
    )


def person_detail(request, pk):
    person = get_object_or_404(
        Veteran,
        pk=pk,
        is_archived=False,
    )

    support_type_dict = dict(SupportType.choices)

    support_types = [
        support_type_dict.get(code, code)
        for code in person.support_types
    ]

    context = {
        "person": person,
        "support_types": support_types,
        "documents": person.documents.all(),
    }

    return render(
        request,
        "person_detail.html",
        context,
    )


def person_create(request):
    if request.method == "POST":
        form = VeteranForm(request.POST)

        if form.is_valid():
            form.save()

            return redirect(
                "persons:persons_list"
            )

    else:
        form = VeteranForm()

    context = {
        "form": form,
        "title": "Додати особу",
    }

    return render(
        request,
        "person_form.html",
        context,
    )


def person_update(request, pk):
    person = get_object_or_404(
        Veteran,
        pk=pk,
        is_archived=False,
    )

    if request.method == "POST":
        form = VeteranForm(
            request.POST,
            instance=person,
        )

        if form.is_valid():
            form.save()

            return redirect(
                "persons:person_detail",
                pk=person.pk,
            )

    else:
        form = VeteranForm(
            instance=person,
        )

    context = {
        "form": form,
        "title": "Редагування особи",
    }

    return render(
        request,
        "person_form.html",
        context,
    )


def person_delete(request, pk):
    person = get_object_or_404(
        Veteran,
        pk=pk,
        is_archived=False,
    )

    if request.method == "POST":
        person.is_archived = True

        person.save(
            update_fields=[
                "is_archived",
            ]
        )

        return redirect(
            "persons:persons_list"
        )

    context = {
        "person": person,
    }

    return render(
        request,
        "person_delete.html",
        context,
    )