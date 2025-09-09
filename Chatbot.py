import os
from atlassian import Jira

jira = Jira(
    url=os.getenv("JIRA_URL"),
    username=os.getenv("JIRA_EMAIL"),
    password=os.getenv("JIRA_API_TOKEN")
)

def get_issue_details(issue_key: str):
    issue = jira.issue(issue_key)
    return {
        "key": issue["key"],
        "summary": issue["fields"]["summary"],
        "status": issue["fields"]["status"]["name"],
        "assignee": issue["fields"]["assignee"]["displayName"] if issue["fields"]["assignee"] else "Unassigned"
    }

def create_issue(project_key: str, summary: str, issue_type: str = "Task"):
    issue = jira.issue_create(fields={
        "project": {"key": project_key},
        "summary": summary,
        "issuetype": {"name": issue_type}
    })
    return issue

def close_issue(issue_key: str):
    transitions = jira.transitions(issue_key)
    done_transition = next((t for t in transitions if t["name"].lower() == "done"), None)
    if done_transition:
        jira.transition_issue(issue_key, done_transition["id"])
        return f"Issue {issue_key} closed."
    return "No 'Done' transition found."

def list_backlog(project_key: str):
    jql = f"project = {project_key} AND sprint in (backlog()) ORDER BY created DESC"
    issues = jira.jql(jql)["issues"]
    return [f"{i['key']}: {i['fields']['summary']}" for i in issues]

def move_issue_to_sprint(issue_key: str, sprint_id: int):
    jira.add_issues_to_sprint(sprint_id, [issue_key])
    return f"Issue {issue_key} moved to sprint {sprint_id}."
