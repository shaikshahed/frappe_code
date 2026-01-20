### Chat App

Multi-user chat as a Frappe custom app

### Installation

You can install this app using the [bench](https://github.com/frappe/bench) CLI:

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app $URL_OF_THIS_REPO --branch develop
bench install-app chat_app
```

### Contributing

This app uses `pre-commit` for code formatting and linting. Please [install pre-commit](https://pre-commit.com/#installation) and enable it for this repository:

```bash
cd apps/chat_app
pre-commit install
```

Pre-commit is configured to use the following tools for checking and formatting your code:

- ruff
- eslint
- prettier
- pyupgrade

### License

mit

**Flutter Multi-User Chat – Frappe Custom App
Overview**

This project implements a production-grade multi-user chat system using Frappe as the application platform and Flutter as the native client, as part of the technical assignment.

Frappe is used not just as a backend, but as the core platform handling:

Authentication and Authorization

Permissions and User Management

Data storage using DocTypes

The Flutter application communicates only through Frappe REST APIs.

**High-Level Architecture**
flowchart LR
    User[User]

    User --> Flutter[Flutter Mobile App]

    Flutter -->|REST APIs| Frappe[Frappe Framework]

    Frappe --> Auth[Authentication & Authorization]
    Frappe --> Permissions[Permissions & Roles]
    Frappe --> DB[(MariaDB)]

    DB --> Chat[Chat DocType]
    DB --> Participant[Chat Participant DocType]
    DB --> Message[Chat Message DocType]

**Data Model (Frappe DocTypes)**
erDiagram
    CHAT {
        string name
        string title
        datetime creation
    }

    CHAT_PARTICIPANT {
        string chat
        string user
    }

    CHAT_MESSAGE {
        string chat
        string sender
        text message
        datetime creation
    }

    CHAT ||--o{ CHAT_PARTICIPANT : has
    CHAT ||--o{ CHAT_MESSAGE : contains

**Message Flow via Frappe APIs**
sequenceDiagram
    participant User
    participant Flutter
    participant Frappe
    participant DB

    User->>Flutter: Login
    Flutter->>Frappe: /api/method/login
    Frappe->>DB: Validate User
    DB-->>Frappe: Success
    Frappe-->>Flutter: Session Created

    Flutter->>Frappe: get_user_chats
    Frappe->>DB: Fetch chats by participant
    DB-->>Frappe: Chat list
    Frappe-->>Flutter: Chat list

    Flutter->>Frappe: send_message
    Frappe->>DB: Save Chat Message
    DB-->>Frappe: Stored
    Frappe-->>Flutter: Success

    Flutter->>Frappe: get_chat_messages (polling)
    Frappe->>DB: Fetch messages
    DB-->>Frappe: Messages
    Frappe-->>Flutter: Messages

**Real-Time / Near Real-Time Updates
**
Near real-time message delivery is implemented using polling, which is an acceptable approach as per the assignment requirements.
The Flutter client periodically fetches new messages from Frappe to keep the UI updated.

**REST APIs
**
The following APIs are exposed by the Frappe custom app:

get_user_chats – Fetch chats the authenticated user participates in

get_chat_messages – Fetch messages for a chat

send_message – Persist a new message

All APIs rely on frappe.session.user to ensure proper authentication and permission enforcement.

Setup Instructions (Frappe)

Create a new Frappe bench

Get the app:
bench get-app chat_app <https://github.com/shaikshahed/frappe_code/edit/develop>
Install the app on a site:
Run migrations:
bench migrate
