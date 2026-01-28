from django.shortcuts import render
from django.views.decorators.http import require_http_methods

from .forms import ResumeAnalyzeForm
from .models import ResumeAnalysis
from .services.analyzer import calculate_match, extract_resume_text


@require_http_methods(["GET", "POST"])
def dashboard(request):
    result = None
    saved = None
    error_message = None

    if request.method == "POST":
        form = ResumeAnalyzeForm(request.POST, request.FILES)
        if form.is_valid():
            resume_file = form.cleaned_data["resume_file"]
            job_description = form.cleaned_data["job_description"]

            # Save first so FileField has a path on disk
            analysis = ResumeAnalysis.objects.create(
                resume_file=resume_file,
                job_description=job_description,
            )

            try:
                resume_text = extract_resume_text(analysis.resume_file.path)
                result = calculate_match(
                    resume_text=resume_text,
                    job_description=job_description,
                    threshold=70.0,
                )

                analysis.score = result["score"]
                analysis.meets_requirements = result["meets_requirements"]
                analysis.matched_skills = result["matched_skills"]
                analysis.missing_skills = result["missing_skills"]
                analysis.jd_skills = result["jd_skills"]
                analysis.save()

                saved = analysis
            except Exception as e:
                error_message = str(e)
        else:
            error_message = "Please fix the form errors and try again."
    else:
        form = ResumeAnalyzeForm()

    recent = ResumeAnalysis.objects.order_by("-created_at")[:10]

    return render(
        request,
        "analyzer/dashboard.html",
        {
            "form": form,
            "result": result,
            "analysis": saved,
            "error_message": error_message,
            "recent": recent,
        },
    )

