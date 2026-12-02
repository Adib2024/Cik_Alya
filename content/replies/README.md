# Comment replies

`replied.csv` logs every comment the hourly reply task has handled, so no
comment is answered twice. `status` is `replied` or `skipped` (spam, abuse,
politics/3R, or anything that needs the owner).

How the task works (scheduled hourly, 12:41-23:41 MYT):

1. `GET /v1/inbox/comments?platform=threads` lists the account's posts with
   comment counts.
2. For posts published 50 minutes to 48 hours ago with comments,
   `GET /v1/inbox/comments/{postId}?accountId=...` returns the comments.
   Comments with `from.isOwner = true` are the account's own (thread parts,
   affiliate reply) and are ignored.
3. Each new comment gets one short, natural reply:
   `POST /v1/inbox/comments/{postId}` with `{accountId, commentId, message}`.

Reply style: casual Malay like the owner, 1-2 sentences, "RM" uppercase,
no asking people to follow/share, no personal medical or financial advice,
no product pushing (on affiliate posts, point to the pinned reply only if asked).
