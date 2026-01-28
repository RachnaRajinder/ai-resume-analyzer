from django import forms


class ResumeAnalyzeForm(forms.Form):
    resume_file = forms.FileField(
        label="Upload Resume (PDF or DOCX)",
        help_text="Supported formats: .pdf, .docx",
    )
    job_description = forms.CharField(
        label="Job Description",
        widget=forms.Textarea(
            attrs={
                "rows": 12,
                "placeholder": "Paste the job description here...",
            }
        ),
    )

    def clean_resume_file(self):
        f = self.cleaned_data["resume_file"]
        name = (f.name or "").lower()
        if not (name.endswith(".pdf") or name.endswith(".docx")):
            raise forms.ValidationError("Please upload a PDF or DOCX file.")
        return f
