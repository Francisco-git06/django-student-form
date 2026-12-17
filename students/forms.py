from django import forms

MAJORS = [(m, m) for m in [
    "Computer Science", "Information Technology", "Cybersecurity",
    "Business", "Engineering", "Other"]]
STANDINGS = [(s, s) for s in ["Freshman", "Sophomore", "Junior", "Senior"]]
LANGUAGES = [(l, l) for l in ["Python", "Java", "JavaScript", "C++", "C#", "SQL"]]


class StudentForm(forms.Form):
    student_name = forms.CharField(
        label="Student Name",
        widget=forms.TextInput(),                      # Text box
        error_messages={'required': 'Student Name cannot be blank.'},
    )
    student_id = forms.CharField(
        label="Student ID",
        widget=forms.TextInput(),                      # Text box
        error_messages={'required': 'Student ID cannot be blank.'},
    )
    major = forms.ChoiceField(
        label="Major", choices=MAJORS,
        widget=forms.Select(),                         # Drop-down
    )
    class_standing = forms.ChoiceField(
        label="Class Standing", choices=STANDINGS,
        widget=forms.RadioSelect(),                    # Radio buttons
    )
    languages = forms.MultipleChoiceField(
        label="Programming Languages Known", choices=LANGUAGES,
        required=False,
        widget=forms.CheckboxSelectMultiple(),         # Checkboxes
    )
    graduation_year = forms.IntegerField(
        label="Expected Graduation Year",
        min_value=2026, max_value=2040,
        widget=forms.NumberInput(attrs={'min': 2026, 'max': 2040}),  # Number input
    )
    comments = forms.CharField(
        label="Comments", required=False,
        widget=forms.Textarea(attrs={'rows': 4, 'cols': 40}),        # Multi-line text area
    )