# Implementation Plan

1. Define the **Notification** entity with fields: `id`, `recipientId` (the **Recipient**), `importantEventType` (one of `task.assigned`, `task.completed`, `comment.added`), `actorId` (the **Actor**), `payload` (event-specific data), `state` (**Unread** | **Read**), `createdAt`

2. Implement **Important Event** detection for `task.assigned`: when a task is assigned, create a **Notification** for the `targetUserId` where `actorId` = assigner, `recipientId` = `targetUserId`, `importantEventType` = `task.assigned`

3. Implement **Important Event** detection for `task.completed`: when a task is completed, if `actorId` ≠ `createdById`, create a **Notification** for the `createdById` where `recipientId` = `createdById`, `actorId` = completer, `importantEventType` = `task.completed`

4. Implement **Important Event** detection for `comment.added`: parse comment body for case-insensitive `@DisplayName` matches; for each matched workspace member where matched user ≠ comment author, create a **Notification** with `recipientId` = mentioned user, `actorId` = comment author, `importantEventType` = `comment.added`

5. Enforce **Actor** ≠ **Recipient** invariant: before creating any **Notification**, assert `actorId` ≠ `recipientId`; skip creation if they would be the same user (covers self-assignment, self-completion, self-mention)

6. Implement **Unread** → **Read** transition: when the **Recipient** opens the Notifications list or views a specific **Notification**, update its `state` from **Unread** to **Read**

7. Add query API: list **Notifications** for a **Recipient** with optional filter by `state` (**Unread** | **Read**), ordered by `createdAt` descending

8. Add real-time/in-app delivery: on **Notification** creation, push to the **Recipient**'s active session (WebSocket or SSE) for immediate in-app display (v1 scope: in-app only)