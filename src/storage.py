

import json


def load_jobs():
    JsonFile = open("jobs.JSON", "r")
    jobs = json.load(JsonFile)
    return jobs

def save_jobs(jobs):
    with open("jobs.JSON", "w") as JsonFile:
        json.dump(jobs, JsonFile)

def test():
    pass