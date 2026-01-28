from django.db import models


class ResumeAnalysis(models.Model):
    resume_file = models.FileField(upload_to="resumes/")
    job_description = models.TextField()

    score = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    meets_requirements = models.BooleanField(default=False)

    matched_skills = models.JSONField(default=list, blank=True)
    missing_skills = models.JSONField(default=list, blank=True)
    jd_skills = models.JSONField(default=list, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        status = "MEETS" if self.meets_requirements else "NOT MEET"
        return f"{status} | {self.score}% | {self.created_at:%Y-%m-%d %H:%M}"
