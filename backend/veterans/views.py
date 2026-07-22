from django.shortcuts import get_object_or_404, redirect, render

from .forms import VeteranForm
from .models import Veteran, VeteranDocument


def dashboard(request):
    context = {
        "total_persons": Veteran.objects.count(),
        "military_count": Veteran.objects.filter(
            veteran_status="MILITARY"
        ).count(),
        "veteran_count": Veteran.objects.filter(
            veteran_status="VETERAN"
        ).count(),
        "support_count": Veteran.objects.filter(
            support_status="ACTIVE"
        ).count(),
        "documents_count": VeteranDocument.objects.count(),
        "recent_persons": Veteran.objects.order_by("-id")[:10],
    }

    return render(request, "dashboard.html", context)


def persons_list(request):
    persons = Veteran.objects.all().order_by("full_name")

    return render(
        request,
        "persons_list.html",
        {
            "persons": persons,
        },
    )


def person_create(request):
    if request.method == "POST":
        form = VeteranForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect("veterans:persons_list")

    else:
        form = VeteranForm()

    return render(
        request,
        "person_form.html",
        {
            "form": form,
            "title": "Додати особу",
        },
    )


def person_update(request, pk):
    person = get_object_or_404(Veteran, pk=pk)

    if request.method == "POST":
        form = VeteranForm(
            request.POST,
            request.FILES,
            instance=person,
        )

        if form.is_valid():
            form.save()
            return redirect("veterans:persons_list")

    else:
        form = VeteranForm(instance=person)

    return render(
        request,
        "person_form.html",
        {
            "form": form,
            "title": "Редагування особи",
        },
    )


def person_delete(request, pk):
    person = get_object_or_404(Veteran, pk=pk)

    if request.method == "POST":
        person.delete()
        return redirect("veterans:persons_list")

    return render(
        request,
        "person_delete.html",
        {
            "person": person,
        },
    )