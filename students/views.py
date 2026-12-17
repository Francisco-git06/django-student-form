from django.shortcuts import render
from .forms import StudentForm


def student_form(request):
    if request.method == 'POST':                 # the Submit "event"
        form = StudentForm(request.POST)
        if form.is_valid():
            # Validation passed: collect values and pass them to the results page
            return render(request, 'students/results.html', {'data': form.cleaned_data})
        # Validation failed: fall through and re-display the form with errors
    else:
        form = StudentForm()
    return render(request, 'students/form.html', {'form': form})