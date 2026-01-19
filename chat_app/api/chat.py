import frappe
from frappe import _

@frappe.whitelist()
def get_user_chats():
    user = frappe.session.user

    if user == "Guest":
        frappe.throw(_("Not permitted"), frappe.PermissionError)

    chat_ids = frappe.get_all(
        "Chat Participant",
        filters={"user": user},
        pluck="chat"
    )

    if not chat_ids:
        return []

    chats = frappe.get_all(
        "Chat",
        filters={"name": ["in", chat_ids]},
        fields=["name", "title", "creation"]
    )

    return chats



@frappe.whitelist()
def send_message(chat, message):
    user = frappe.session.user

    if user == "Guest":
        frappe.throw(_("Not permitted"), frappe.PermissionError)

    if not frappe.db.exists("Chat Participant", {
        "chat": chat,
        "user": user
    }):
        frappe.throw(_("You are not allowed to send messages to this chat"))

    msg = frappe.get_doc({
        "doctype": "Chat Message",
        "chat": chat,
        "sender": user,
        "message": message
    })

    msg.insert(ignore_permissions=True)
    frappe.db.commit()

    return {
        "status": "success",
        "message": "Message sent successfully"
    }



@frappe.whitelist()
def get_chat_messages(chat_id):
    user = frappe.session.user

    if user == "Guest":
        frappe.throw(_("Not permitted"), frappe.PermissionError)

    # Check if user is participant of this chat
    is_participant = frappe.db.exists(
        "Chat Participant",
        {"chat": chat_id, "user": user}
    )

    if not is_participant:
        frappe.throw(_("Not permitted"), frappe.PermissionError)

    messages = frappe.get_all(
        "Chat Message",
        filters={"chat": chat_id},
        fields=["sender", "message", "sent_at"],
        order_by="sent_at asc"
    )

    return messages

