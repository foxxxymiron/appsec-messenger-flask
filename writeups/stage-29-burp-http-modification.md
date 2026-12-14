# Stage 30: DAST — Modifying HTTP Requests with Burp Suite

## Challenge Description
The objective of this stage is to demonstrate basic HTTP request modification using Burp Suite. Since Burp was already used during earlier PortSwigger labs, this stage serves as a simple, practical demonstration of intercepting and modifying a request from the messenger application.

## Vulnerability Analysis / Context
Burp Suite acts as an intercepting proxy between the browser and the server. It allows the tester to pause HTTP traffic, inspect requests and responses, and modify them before forwarding. This capability is the foundation of most web security testing: bypassing client-side validation, tampering with parameters, and testing server-side trust boundaries.

## Exploitation Steps / Implementation
1. **Setup:** Started the local Flask messenger and configured the browser to route traffic through Burp Proxy.
2. **Capture:** Sent a message in the chat, which produced a `POST /api/messages` request with a JSON body: `{"text": "привет3", "recipient": "Иван"}`.
3. **Modification:** Sent the captured request to Burp Repeater, changed the `text` field to `"MODIFIED_BY_BURP"`, and forwarded it to the server.
4. **Result:** The server responded with `{"status": "ok"}`, and the new message appeared in the chat, confirming that the server accepted the modified request.

## Evidence
**1. Burp Repeater with modified request body:**
![Burp Repeater Modified](../static/screenshots/burp-suite/01-burp-repeater-modified.png)

**2. Chat showing the modified message:**
![Chat Modified Message](../static/screenshots/burp-suite/02-chat-modified-message.png)

## Mitigation / Secure Configuration
This stage is a demonstration of request interception, not a vulnerability exploitation. The key takeaway is that any data sent by the client can be modified before reaching the server. Therefore, all security controls (validation, authorization, business logic checks) must be enforced on the server side, never on the client.

**Note:** Burp Suite was already used during earlier PortSwigger labs; this stage confirms the ability to intercept and modify HTTP traffic against a custom application.