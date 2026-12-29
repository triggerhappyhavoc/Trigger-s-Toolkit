# Overview
This markdown file specifies the definition of a Finding and how it is formatted.
Each findings has two formats:
1. JSON (`.json`): Stores metadata and information about a given finding in a standarised format ingestable by other tools.
2. Markdown (`.md`): Generated from the JSON file, this format is used as a presentation and editorial layer. Changes made to this Markdown are then reflected back to the JSON file.

# Finding Data (JSON)
The following code block describes the format a Finding is recorded in (as a JSON file):
```json
[
    "findings":[
            "findingInstance":{
                "findingId":"<guid>",
                "dataTier":"<tier>",
                "lastModified":"<tier>",
                "title":"<string>",
                "risk":"<string>",
                "affectedAssets":"<string>",
                "description":"<string>",
                "impactRating":"<string>",
                "impactRationale":"<string>",
                "likelihoodRating":"<string>",
                "likelihoodRationale":"<string>",
                "remediation":"<string>",
                "notes":"<string>",
                "evidence":[
                    "evidenceInstance":{
                        "evidenceId":"<guid>",
                        "evidenceName":"<string>",
                        "evidenceRelevantSection":"<string>",
                        "evidenceComment":"<string>",
                        "evidenceUrl":"<string>"
                    },
                                "evidenceInstance":{
                        "evidenceId":"<guid>",
                        "evidenceName":"<string>",
                        "evidenceRelevantSection":"<string>",
                        "evidenceComment":"<string>",
                        "evidenceUrl":"<string>"
                    }
                ]
            },
            "findingInstance":{
                "findingId":"<guid>",
                "dataTier":"<tier>",
                "lastModified":"<tier>",
                "title":"<string>",
                "risk":"<string>",
                "affectedAssets":"<string>",
                "description":"<string>",
                "impactRating":"<string>",
                "impactRationale":"<string>",
                "likelihoodRating":"<string>",
                "likelihoodRationale":"<string>",
                "remediation":"<string>",
                "notes":"<string>",
                "evidence":[
                    "evidenceInstance":{
                        "evidenceId":"<guid>",
                        "evidenceName":"<string>",
                        "evidenceRelevantSection":"<string>",
                        "evidenceComment":"<string>",
                        "evidenceUrl":"<string>"
                    },
                                "evidenceInstance":{
                        "evidenceId":"<guid>",
                        "evidenceName":"<string>",
                        "evidenceRelevantSection":"<string>",
                        "evidenceComment":"<string>",
                        "evidenceUrl":"<string>"
                    }
                ]
            }
    ]
]
```

# Finding Data (Markdown)
```markdown
# Finding ID
<some-UUID-here>

# Data Tier
Silver

# Title
Insecure Direct Object Reference - User Profile

# Risk
High

# Asset
https://target.site/users/<id>/profile

# Description
The URL to the User Profile webpage of the target.site Web Application accepts a numeric ID as an identifier for a user on the Web Application. The Web Application then returns the User Profile webpage for the corrisponding associated with the corrisponding ID, with visible prompt for authorisation. This can be performed by any user who has successfully authenticated into the Web Application. It should be noted that the `id` was identified sequentially ascending; with the first user on the system identified as User ID `0`.

# Attack Scenario
By incrementing the `id` parameter. An authenticated attacker can enumerate information present on the User Profile webpage for all users on the target.site Web Application. This leads to the disclosure of Personally Identifiable Information (PII), such as full name, address, and Date of Birth, as well as other information such as email address, mobile number, and other account metadata. Note that this cannot be performed without authentication.

# Remediation
Enforce authorisation checks accross all access attempts to User Profiles. Ideally, the user should only be able to access their own User Profile, which can be validated by checking if the current user's session matches the User Profile.
Additionally, replace the use of the sequential `id` with a generated `UUID` to decrease the liklihood of an attacker successfully guessing a valid User Profile's identifier.
Furthermore, it is recommended to implement rate Limi

# Steps to Reproduce
1. Log in as a regular user
2. Capture a HTTP `GET` request to `https://target.site/users/<id>/profile`
3. Modify the `id` field of the URL
4. Observe that the User Profile associated to the specified `id` is returned.

# Notes
This finding was validated using 40 sequential IDs (0-40) which were found to be valid during testing.
```
```markdown
# Title
Reflected Cross-Site Scripting - Search Parameter

# Risk
Medium

# Asset
https://target.site/search?q=<query>

# Description
The Search feature of the target.site Web Application reflects the value of the `q` query parameter directly into the HTML response without output encoding or input sanitisation. When a request is made to the Search endpoint, the submitted `q` value is echoed back inside the results heading (e.g. `You searched for: <value>`). Because the value is placed into the page unescaped, a crafted `q` value containing HTML or JavaScript is rendered and executed by the victim's browser in the context of the target.site origin. This can be triggered by any user, authenticated or unauthenticated, who follows a crafted link.

# Attack Scenario
By embedding a JavaScript payload in the `q` parameter and delivering the resulting URL to a victim (for example via email or a chat message), an attacker can execute arbitrary script in the victim's session. This enables theft of session cookies, forging of authenticated requests on the victim's behalf, and modification of page content to support phishing. Because the endpoint does not require authentication, the payload also executes for unauthenticated visitors, broadening the pool of potential victims.

# Remediation
Apply context-aware output encoding to the `q` value wherever it is reflected into the response, encoding HTML special characters (`<`, `>`, `&`, `"`, `'`) before rendering. Validate input server-side against an expected character set for search terms. Additionally, deploy a restrictive Content-Security-Policy header (for example disallowing inline script) to reduce the impact of any residual injection.

# Steps to Reproduce
1. Browse to `https://target.site/search?q=test`
2. Observe that the value `test` is reflected into the results heading
3. Replace the `q` value with `<script>alert(document.domain)</script>` and submit the request
4. Observe that the injected script executes in the browser

# Notes
The payload executed in both authenticated and unauthenticated sessions during testing. No WAF or input filtering was observed to block the payload.
```
```markdown
# Title
Anonymous SMB Share Exposes Backup Credentials

# Asset
\\10.10.14.22\Backups (FILESERVER01.phantom.corp)

# Risk
High

# Description
The `Backups` SMB share hosted on FILESERVER01.phantom.corp permits access by the `Anonymous Logon` / null session, requiring no credentials to connect or list contents. The share contains a directory of nightly backup artefacts, including a scheduled-task export (`nightly_backup.xml`) that embeds the clear-text password for the `SVC_BACKUP@PHANTOM.CORP` service account. Any host able to reach TCP/445 on the file server can read this file, retrieving a valid domain credential without authentication.

# Attack Scenario
An unauthenticated attacker with network access to the file server connects to the `Backups` share over a null session, reads `nightly_backup.xml`, and recovers the clear-text password for `SVC_BACKUP`. Using this credential, the attacker gains authenticated access to the domain as that service account, which can then be leveraged for onward enumeration and lateral movement. The absence of any authentication requirement means the credential can be recovered from an unmanaged or attacker-controlled device on the same network segment.

# Remediation
Remove `Anonymous Logon` and `Everyone` from the share and NTFS permissions, restricting access to only the specific accounts that require it. Remove clear-text credentials from all backup artefacts and migrate the service to a Group Managed Service Account (gMSA) so that no password is stored or exported. Rotate the `SVC_BACKUP` password immediately, as it should be considered compromised.

# Steps to Reproduce
1. From an unauthenticated host, run `smbclient -N -L //10.10.14.22/` and confirm the `Backups` share is listed
2. Connect with a null session: `smbclient -N //10.10.14.22/Backups`
3. Download the backup export: `get nightly_backup.xml`
4. Open the file and observe the clear-text password within the `<Password>` element

# Notes
Access was confirmed using a null session with no credentials supplied. The recovered credential authenticated successfully against the domain during testing.
```