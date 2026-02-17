# Email Domain Usage Analysis
# list of employee email IDs
emails = [
    "ravi@gmail.com",
    "anita@yahoo.com",
    "kiran@gmail.com",
    "suresh@gmail.com",
    "meena@yahoo.com"
]
domain_count = {}
# counting users per email domain
for email in emails:
    domain = email.split("@")[1]

    if domain in domain_count:
        domain_count[domain] += 1
    else:
        domain_count[domain] = 1
# total number of users
total_users = len(emails)
# calculating and displaying percentage usage
for domain, count in domain_count.items():
    percentage = (count / total_users) * 100
    print(domain + ":", str(int(percentage)) + "%")
