# Overview
This markdown file specifies the definition of a Finding and how it is formatted.
Each findings has two formats:
1. JSON (`.json`): Stores metadata and information about a given finding in a standarised format ingestable by other tools.
2. Markdown (`.md`): Generated from the JSON file, this format is used as a presentation and editorial layer. Changes made to this Markdown are then reflected back to the JSON file.

When creating JSON and Markdown files, the following format must be used:
- `<pentest-name>-<timestamp>.<filetype>`

Findings are also catagorised on Data Tier (`dataTier`), which outlines the quality of the finding writeup, confidence on it's correctness, and if it has undergone review and is ready for publishing. The teirs are as follows:
- **Gold**: Finding writeup has been completed, finding confidence is firm/certin, evidence has been attatched, and finding has undergone review (human review).
- **Silver**: Finding is completed, finding confidence is tentative/pending confirmation/further evidence, evidence is complete or incomplete, finding has not undergone review.
- **Bronze**: Finding is incomplete, finding cofidence is tentative, evidence is incomplete, finding has not undergone review.

# Finding Data (JSON)
The following code block describes the format a Finding is recorded in (as a JSON file):
```json
{
    "findings": [
        {
            "findingInstance": {
                "findingId": "<guid>",
                "dataTier": "<tier>",
                "lastModified": "<iso8601-datetime>",
                "title": "<string>",
                "risk": "<critical|high|medium|low|informational>",
                "affectedAssets": "<string>",
                "description": "<string>",
                "attackScenario": "<string>",
                "impactRating": "<high|medium|low>",
                "impactRationale": "<string>",
                "likelihoodRating": "<high|medium|low>",
                "likelihoodRationale": "<string>",
                "remediation": "<string>",
                "stepsToReproduce": "<string>",
                "notes": "<string>",
                "evidence": [
                    {
                        "evidenceInstance": {
                            "evidenceId": "<guid>",
                            "evidenceName": "<string>",
                            "evidenceRelevantSection": "<string>",
                            "evidenceComment": "<string>",
                            "evidenceUrl": "<string>"
                        }
                    },
                    {
                        "evidenceInstance": {
                            "evidenceId": "<guid>",
                            "evidenceName": "<string>",
                            "evidenceRelevantSection": "<string>",
                            "evidenceComment": "<string>",
                            "evidenceUrl": "<string>"
                        }
                    }
                ]
            }
        },
        {
            "findingInstance": {
                "findingId": "<guid>",
                "dataTier": "<tier>",
                "lastModified": "<iso8601-datetime>",
                "title": "<string>",
                "risk": "<critical|high|medium|low|informational>",
                "affectedAssets": "<string>",
                "description": "<string>",
                "attackScenario": "<string>",
                "impactRating": "<high|medium|low>",
                "impactRationale": "<string>",
                "likelihoodRating": "<high|medium|low>",
                "likelihoodRationale": "<string>",
                "remediation": "<string>",
                "stepsToReproduce": "<string>",
                "notes": "<string>",
                "evidence": [
                    {
                        "evidenceInstance": {
                            "evidenceId": "<guid>",
                            "evidenceName": "<string>",
                            "evidenceRelevantSection": "<string>",
                            "evidenceComment": "<string>",
                            "evidenceUrl": "<string>"
                        }
                    },
                    {
                        "evidenceInstance": {
                            "evidenceId": "<guid>",
                            "evidenceName": "<string>",
                            "evidenceRelevantSection": "<string>",
                            "evidenceComment": "<string>",
                            "evidenceUrl": "<string>"
                        }
                    }
                ]
            }
        }
    ]
}
```

# Finding Data (Markdown)
Data from the JSON format is directly transferred into Markdown.
```markdown
# Finding ID
56cb24cb-e90c-4b4c-a422-f2621352a439

# Data Tier
Silver

# Last Modified
2026-12-18T09:42:11Z

# Title
Insecure Direct Object Reference - User Profile

# Risk
High

# Affected Assets
https://target.site/users/<id>/profile

# Description
The URL to the User Profile webpage of the target.site Web Application accepts a numeric ID as an identifier for a user on the Web Application. The Web Application then returns the User Profile webpage for the corrisponding associated with the corrisponding ID, with visible prompt for authorisation. This can be performed by any user who has successfully authenticated into the Web Application. It should be noted that the `id` was identified sequentially ascending; with the first user on the system identified as User ID `0`.

# Attack Scenario
By incrementing the `id` parameter, an authenticated attacker can enumerate information present on the User Profile webpage for all users on the target.site Web Application. This leads to the disclosure of Personally Identifiable Information (PII), such as full name, address, and Date of Birth, as well as other information such as email address, mobile number, and other account metadata. Note that this cannot be performed without authentication.

# Impact Rating
High

# Impact Rationale
Mass disclosure of customer PII — full name, address, Date of Birth and contact details — across the entire user base carries significant regulatory (data-protection) and reputational consequences, warranting a high impact rating.

# Likelihood Rating
High

# Likelihood Rationale
Exploitation requires only an authenticated low-privilege account and a single modified `GET` request. Because identifiers are sequential and ascending from `0`, valid records are trivially predictable and the entire user base can be enumerated with a simple automated loop, making exploitation highly likely.

# Remediation
Enforce authorisation checks accross all access attempts to User Profiles. Ideally, the user should only be able to access their own User Profile, which can be validated by checking if the current user's session matches the User Profile.
Additionally, replace the use of the sequential `id` with a generated `UUID` to decrease the liklihood of an attacker successfully guessing a valid User Profile's identifier.
Furthermore, it is recommended to implement rate limiting on the endpoint to slow automated enumeration of identifiers.

# Steps to Reproduce
1. Log in as a regular user
2. Capture a HTTP `GET` request to `https://target.site/users/<id>/profile`
3. Modify the `id` field of the URL
4. Observe that the User Profile associated to the specified `id` is returned.

# Notes
This finding was validated using 40 sequential IDs (0-40) which were found to be valid during testing.

# Evidence
- evidenceId: aface547-b8fb-4ba6-a635-55070c4f01fc
  evidenceName: idor_profile_id12_response.png
  evidenceRelevantSection: Description
  evidenceComment: Profile page for user ID 12 returned while authenticated as user ID 7, with no authorisation error.
  evidenceUrl: https://evidence.store/phantom/idor/idor_profile_id12_response.png
- evidenceId: d815721f-06f7-42a9-b802-186e40d231cb
  evidenceName: idor_sequential_enum.txt
  evidenceRelevantSection: Likelihood Rationale
  evidenceComment: Burp Intruder output showing HTTP 200 responses for sequential IDs 0 through 40.
  evidenceUrl: https://evidence.store/phantom/idor/idor_sequential_enum.txt
```
```markdown
# Finding ID
08c1813e-085f-42c6-a8ef-cd03ea42f75c

# Data Tier
Bronze

# Last Modified
2026-12-20T16:05:47Z

# Title
Reflected Cross-Site Scripting - Search Parameter

# Risk
Medium

# Affected Assets
https://target.site/search?q=<query>

# Description
The Search feature of the target.site Web Application reflects the value of the `q` query parameter directly into the HTML response without output encoding or input sanitisation. When a request is made to the Search endpoint, the submitted `q` value is echoed back inside the results heading (e.g. `You searched for: <value>`). Because the value is placed into the page unescaped, a crafted `q` value containing HTML or JavaScript is rendered and executed by the victim's browser in the context of the target.site origin. This can be triggered by any user, authenticated or unauthenticated, who follows a crafted link.

# Attack Scenario
By embedding a JavaScript payload in the `q` parameter and delivering the resulting URL to a victim (for example via email or a chat message), an attacker can execute arbitrary script in the victim's session. This enables theft of session cookies, forging of authenticated requests on the victim's behalf, and modification of page content to support phishing. Because the endpoint does not require authentication, the payload also executes for unauthenticated visitors, broadening the pool of potential victims.

# Impact Rating
Medium

# Impact Rationale
Successful exploitation runs attacker-controlled script in the victim's browser within the target.site origin, enabling session-cookie theft, actions performed as the victim, and phishing content. Impact is constrained to individual victims who interact with a crafted link rather than the application as a whole, warranting a medium rating.

# Likelihood Rating
Medium

# Likelihood Rationale
The payload fires without authentication, which widens the pool of potential victims, but exploitation still depends on social-engineering a victim into following a crafted URL. No WAF or input filtering was observed to impede delivery, making exploitation moderately likely.

# Remediation
Apply context-aware output encoding to the `q` value wherever it is reflected into the response, encoding HTML special characters (`<`, `>`, `&`, `"`, `'`) before rendering. Validate input server-side against an expected character set for search terms. Additionally, deploy a restrictive Content-Security-Policy header (for example disallowing inline script) to reduce the impact of any residual injection.

# Steps to Reproduce
1. Browse to `https://target.site/search?q=test`
2. Observe that the value `test` is reflected into the results heading
3. Replace the `q` value with `<script>alert(document.domain)</script>` and submit the request
4. Observe that the injected script executes in the browser

# Notes
The payload executed in both authenticated and unauthenticated sessions during testing. No WAF or input filtering was observed to block the payload.

# Evidence
- evidenceId: 5d9c2420-b8be-4145-b96a-6198f695be8e
  evidenceName: xss_alert_domain.png
  evidenceRelevantSection: Description
  evidenceComment: Browser rendering the alert(document.domain) dialog after submitting the crafted q parameter.
  evidenceUrl: https://evidence.store/phantom/xss/xss_alert_domain.png
- evidenceId: 1ad965c6-8eba-4442-b449-8b95c283b83f
  evidenceName: xss_reflected_response.txt
  evidenceRelevantSection: Impact Rationale
  evidenceComment: Raw HTTP response showing the unescaped q value reflected inside the results heading.
  evidenceUrl: https://evidence.store/phantom/xss/xss_reflected_response.txt
```
```markdown
# Finding ID
4ec34469-045b-40c7-9b0e-00eb5c1fc6ba

# Data Tier
Gold

# Last Modified
2026-12-22T11:28:03Z

# Title
Anonymous SMB Share Exposes Backup Credentials

# Risk
High

# Affected Assets
\\10.10.14.22\Backups (FILESERVER01.phantom.corp)

# Description
The `Backups` SMB share hosted on FILESERVER01.phantom.corp permits access by the `Anonymous Logon` / null session, requiring no credentials to connect or list contents. The share contains a directory of nightly backup artefacts, including a scheduled-task export (`nightly_backup.xml`) that embeds the clear-text password for the `SVC_BACKUP@PHANTOM.CORP` service account. Any host able to reach TCP/445 on the file server can read this file, retrieving a valid domain credential without authentication.

# Attack Scenario
An unauthenticated attacker with network access to the file server connects to the `Backups` share over a null session, reads `nightly_backup.xml`, and recovers the clear-text password for `SVC_BACKUP`. Using this credential, the attacker gains authenticated access to the domain as that service account, which can then be leveraged for onward enumeration and lateral movement. The absence of any authentication requirement means the credential can be recovered from an unmanaged or attacker-controlled device on the same network segment.

# Impact Rating
High

# Impact Rationale
Recovery of the clear-text `SVC_BACKUP` password grants an attacker authenticated access to the domain as that service account, which can then be leveraged for onward enumeration and lateral movement. Exposure of a standing domain credential to any network-adjacent host represents a serious loss of confidentiality and a foothold for domain compromise, warranting a high impact rating.

# Likelihood Rating
High

# Likelihood Rationale
No authentication is required: any host able to reach TCP/445 on the file server can read the credential, including an unmanaged or attacker-controlled device on the same network segment. The absence of access controls and the predictable location of the artefact make exploitation highly likely.

# Remediation
Remove `Anonymous Logon` and `Everyone` from the share and NTFS permissions, restricting access to only the specific accounts that require it. Remove clear-text credentials from all backup artefacts and migrate the service to a Group Managed Service Account (gMSA) so that no password is stored or exported. Rotate the `SVC_BACKUP` password immediately, as it should be considered compromised.

# Steps to Reproduce
1. From an unauthenticated host, run `smbclient -N -L //10.10.14.22/` and confirm the `Backups` share is listed
2. Connect with a null session: `smbclient -N //10.10.14.22/Backups`
3. Download the backup export: `get nightly_backup.xml`
4. Open the file and observe the clear-text password within the `<Password>` element

# Notes
Access was confirmed using a null session with no credentials supplied. The recovered credential authenticated successfully against the domain during testing.

# Evidence
- evidenceId: dac2bc26-c15c-4753-9ad9-f2f54b207896
  evidenceName: smb_null_session_listing.png
  evidenceRelevantSection: Description
  evidenceComment: smbclient null-session directory listing of the Backups share with no credentials supplied.
  evidenceUrl: https://evidence.store/phantom/smb/smb_null_session_listing.png
- evidenceId: c6e6fa9f-62c1-4164-8ae0-ee5e3e1b1011
  evidenceName: nightly_backup_password.png
  evidenceRelevantSection: Impact Rationale
  evidenceComment: Contents of nightly_backup.xml showing the clear-text SVC_BACKUP password within the Password element (redacted in report).
  evidenceUrl: https://evidence.store/phantom/smb/nightly_backup_password.png
```