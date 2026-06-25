def add_job(jobs, company, role, location, status, notes=""):
    job = {
        "company": company,
        "role": role,
        "location": location,
        "status": status,
        "notes": notes
    }
    jobs.append(job)

def list_jobs(jobs):
    for job in jobs:
        print(f"Company: {job['company']}, Role: {job['role']}, Location: {job['location']}, Status: {job['status']}, Notes: {job['notes']}")
    pass

def filter_jobs(jobs, status=None, location=None):
    filtered_jobs = jobs
    if status != None:
        filtered_jobs = [job for job in filtered_jobs if job['status'] == status]
    if location != None:
        filtered_jobs = [job for job in filtered_jobs if job['location'] == location]
    return filtered_jobs

