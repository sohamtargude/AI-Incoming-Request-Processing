def complaint_workflow():

    actions = [
        "Complaint Ticket Created",
        "Billing Team Notified",
        "Customer Apology Generated",
        "Follow-up Scheduled"
    ]

    return actions

def general_enquiry_workflow():

    actions = [
        "Knowledge Base Searched",
        "AI Response Generated",
        "Customer Notified",
        "Marked as Resolved"
    ]

    return actions

def service_request_workflow():

    actions = [
        "Service Ticket Created",
        "Assigned to Support Team",
        "Confirmation Email Sent",
        "SLA Started"
    ]

    return actions

def escalation_workflow():

    actions = [
        "Urgent Case Flagged",
        "Human Review Requested",
        "Supervisor Notified",
        "Urgent Acknowledgement Generated",
        "Automatic Resolution Paused"
    ]

    return actions

def execute_workflow(request_type):

    if request_type == "Complaint":
        return complaint_workflow()

    elif request_type == "General Enquiry":
        return general_enquiry_workflow()

    elif request_type == "Service Request":
        return service_request_workflow()

    elif request_type == "Escalation / Urgent":
        return escalation_workflow()

    else:
        return ["Unknown Request Type"]

