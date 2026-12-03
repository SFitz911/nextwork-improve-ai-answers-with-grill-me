# Notifications Context

This context defines how users are informed of important events in the workspace. It is in-app only for v1.

## Language

**Notification**:
A record that an **Important Event** occurred, created for a specific **Recipient**. A Notification is **Unread** until the Recipient opens it.

**Important Event**:
One of three triggers that creates a Notification:
- A task is assigned to you (`task.assigned` where you are the `targetUserId`)
- A task you created is completed by someone else (`task.completed` where you are the `createdById` and the `actorId` is someone else)
- A comment @mentions you by display name (case-insensitive match in `comment.added`)

**Recipient**:
The user who receives a Notification. The Recipient is never the **Actor** of the event that triggered it.

**Actor**:
The user who performed the action that triggered an Important Event. The Actor never receives a Notification for their own action.

**Mention**:
A display-name match in a comment body, prefixed with `@` (e.g., `@Ben`). Matching is case-insensitive. Only workspace members can be mentioned. A Mention triggers a Notification for the matched user (if they are not the comment author).

**Unread**:
A Notification state meaning the Recipient has not yet opened it in the app. Becomes **Read** when the Recipient views the Notifications list or the specific Notification.

**Read**:
A Notification state meaning the Recipient has opened it. No further action is required.