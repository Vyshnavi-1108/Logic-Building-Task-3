# Duplicate User ID Detection
# list of user IDs
user_ids = ["user1", "user2", "user1", "user3", "user1", "user3"]
# initial count is empty
user_count = {}
# counting occurrences of each user ID
for uid in user_ids:
    if uid in user_count:
        user_count[uid] += 1
    else:
        user_count[uid] = 1
# displaying duplicate user IDs
for uid, count in user_count.items():
    if count > 1:
        print(uid, "→", count, "times")
