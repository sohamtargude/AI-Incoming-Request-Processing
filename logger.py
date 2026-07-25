import csv
import os


def log_request(customer_request, request_type, urgency, reason, actions):

    file_exists = os.path.isfile("request_logs.csv")

    with open("request_logs.csv", "a", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Customer Request",
                "Request Type",
                "Urgency",
                "Reason",
                "Actions"
            ])

        writer.writerow([
            customer_request,
            request_type,
            urgency,
            reason,
            ", ".join(actions)
        ])