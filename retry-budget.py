#Asking the user for the webhook or integration name and format each word with .title()
service_name = input("Webhook or service name: ").title()

#Asking for space seperated environment/event tags and split inot a list
raw_tags = input("Environment or event tags (space-seperated): ").split()

#Read whole-number values using int()
max_attempts = int(input("Maximum delivery attempts:"))
total_events = int(input("Total incoming webhook events: "))
worker_pool_size = int(input("Number of worker slots (for remainder check): "))

#Read decimal timing values using float()
timeout_per_attempt_sec = float(input("Timeout per attempt in seconds (Eg. 2.5): "))
total_sla_budget_sec = float(input("Total SLA time budget in seconds (eg. 15.0):"))

#Multiply attempts by timeout per attempt (*) to find worst-case time for one event
worst_case_sec = max_attempts * timeout_per_attempt_sec

#Subtracting worst case time from total SLA budget with (-) to see remaining buffer time
remaining_buffer_sec = total_sla_budget_sec - worst_case_sec

#Adding one extra recovery attempt with (+) to see an expanded attempt count
plus_one_attempt = max_attempts + 1

#Divide total SLA budget by max attempts with (/) to get average seconds per attempt slot
avg_sec_per_attempt = total_sla_budget_sec/max_attempts

#Using modulo (%) to find leftover events after distributing evenly across worker slots
leftover_events = total_events % worker_pool_size

#Now printing a clean summary using f-strings
print("\n---Webhook Retry & Timeout Budget---")
print(f"Service: {service_name}")
print(f"Tags: {raw_tags}")
print(f"Worst-case time per event: {worst_case_sec}")
print(f"Remaining SLA buffer: {remaining_buffer_sec}")
print(f"Attempts +1 recovery try: {plus_one_attempt}")
print(f"Average SLA budget per attempt: {avg_sec_per_attempt}")
print(f"Leftover events after worker split: {leftover_events}")

#Run