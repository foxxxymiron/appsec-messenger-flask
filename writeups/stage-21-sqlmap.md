SQLmap Automation (Stage 21)

Vulnerability Description
The application contains a user profile functionality (`/profile`) that accepts a `user` GET parameter to look up an account by username.
The vulnerable code built the SQL statement with an f-string, embedding user input directly into the query: `query = f"SELECT username, email, coins FROM users WHERE username = '{user}'"`. Because the input was concatenated instead of bound, an attacker could break out of the string literal and append arbitrary SQL. Although the page is designed to render only public fields (username, email, coins), a UNION-based injection allowed reading unrelated columns — including plaintext passwords — from the same table.
Tooling: sqlmap <version>, target `http://127.0.0.1:5000` (local Flask stand), back-end DBMS SQLite.

Exploitation Steps

Manual Exploitation
Logged in to the messenger and opened the profile page.
Supplied a UNION payload through the `user` parameter:
admin' UNION SELECT username, password, coins FROM users--
URL-encoded form for reproducibility:
admin%27%20UNION%20SELECT%20username,password,coins%20FROM%20users--
The injected SELECT matched the original column count (3), so the database returned the `password` column in the position rendered as the email field.

Automated Exploitation (sqlmap)
Step 2.1: Discovery
The endpoint requires authentication, so a valid Flask session cookie was supplied with `--cookie`.
sqlmap -u "http://127.0.0.1:5000/profile?user=admin" --cookie="session=<SESSION_TOKEN>" --batch --dbs
sqlmap confirmed the `user` parameter as injectable and fingerprinted the back-end as SQLite:
Parameter: user (GET)
    Type: UNION query
    Title: Generic UNION query (NULL) - 3 columns
Database enumeration via `--dbs` is not applicable to SQLite: it is a single-file engine with no notion of multiple databases, so sqlmap reports only the current one. Schema enumeration therefore proceeds directly against `sqlite_master` rather than `information_schema`.

Step 2.2: Database Dump
sqlmap -u "http://127.0.0.1:5000/profile?user=admin" --cookie="session=<SESSION_TOKEN>" --batch -T users --dump
sqlmap extracted the full `users` table, including the plaintext passwords of all 5 accounts. Because the injection is UNION-based, the data was returned in-band rather than reconstructed character by character.

Evidence
Manual UNION Injection
![Manual UNION Injection](../static/screenshots/stage-21-sqlmap/01-manual-union.png)
Automated Database Dump
![Automated Database Dump](../static/screenshots/stage-21-sqlmap/02-sqlmap-dump.png)

Mitigation
The raw f-string query was replaced with a parameterized query (prepared statement), so SQL logic and user input are transmitted separately.
Parameterized Query: the placeholder `?` is used instead of string interpolation, and the value is passed as a bound parameter tuple to `conn.execute()`.
Data/Code Separation: the database engine treats the supplied value strictly as data, so no injected SQL is parsed or executed. Input filtering is not relied upon.
Credential Storage (secondary finding): the dump exposed plaintext passwords. Parameterization does not address this; passwords must be stored as salted hashes (bcrypt/argon2) so that a database read does not directly yield usable credentials.

Fixed Code
Vulnerable:
query = f"SELECT username, email, coins FROM users WHERE username = '{user}'"
user_data = conn.execute(query).fetchone()
Fixed:
query = "SELECT username, email, coins FROM users WHERE username = ?"
user_data = conn.execute(query, (user,)).fetchone()

Evidence (Defense)
Fixed Code
Exploit Failed (Not Injectable)
The same UNION payload no longer alters the query: the value is bound as a literal string and no password data is returned.
The sqlmap scan was repeated against the fixed endpoint with identical options; the tool reported the parameter as not injectable.
![Exploit Failed (Not Injectable)](../static/screenshots/stage-21-sqlmap/03-sqlmap-not-injectable.png)