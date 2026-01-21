def generate_email(result, reason=None):
    if result == "reject":
        return f"""
Dear Candidate,

Thank you for your submission.

Unfortunately, your video was rejected due to:
{reason}

Please feel free to reapply.

Regards,
Hiring Team
"""
    else:
        return """
Dear Candidate,

Your introduction video has passed the initial screening.
We will get back to you with next steps.

Regards,
Hiring Team
"""
