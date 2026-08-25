# BluePeak Systems IT Security Policy

## Account Security

Company account passwords must contain at least 14 characters.

Multi-factor authentication is mandatory for company email, source-code repositories, cloud administration systems, and the corporate VPN.

Employees must not share passwords or authentication tokens with colleagues. Shared team credentials should be stored only in an approved company secrets-management system.

Passwords used for company accounts must not be reused for personal services.

If an employee believes that a password, API key, or authentication token has been exposed, the credential must be changed or revoked as soon as possible and the security team must be notified.

## Network Access

Employees working from an untrusted or public network must use the corporate VPN before accessing internal company services.

Home networks protected by a private router and modern Wi-Fi encryption are not classified as public networks, but employees should still use the VPN when accessing systems specifically marked as VPN-only.

Employees must not disable security controls on the corporate VPN client.

Sensitive company information should not be accessed through public computers, shared hotel computers, or other devices that are not managed by the employee or the company.

## Company Devices

Company laptops must use full-disk encryption and automatic screen locking.

Security updates must not be permanently disabled. Employees should restart their computers when required to complete important operating-system or security updates.

Company confidential information must not be copied to personal cloud-storage accounts.

Employees should lock their computer whenever they leave it unattended.

Company devices must not be shared with family members, friends, or other unauthorized persons.

Lost or stolen company laptops, phones, or other devices must be reported to the security team immediately.

Employees leaving the company must return all company-owned devices and storage media.

## Software Installation

Employees should install software on company devices only from trusted sources.

Software that requires administrator privileges should be installed only when it is necessary for legitimate business purposes.

Unlicensed software, pirated applications, and tools obtained from untrusted download sites must not be installed on company devices.

Employees who are unsure whether an application is permitted should contact the IT team before installing it.

Browser extensions that can access company data should be limited to tools required for business purposes.

## Email and Phishing

Employees should verify unexpected requests for passwords, authentication codes, payments, or confidential information before responding.

Suspicious links and attachments should not be opened.

Emails requesting unusual financial transactions or changes to payment details should be verified using a separate communication channel.

Suspected phishing messages should be reported using the company's phishing-reporting process or forwarded to the security team.

Employees must never provide multi-factor authentication codes in response to an email, chat message, or phone request.

## Data Handling

Confidential company information should be stored only in approved company systems.

Employees must not send confidential information to personal email accounts.

Sensitive files should be shared only with people who require access for a legitimate business purpose.

When confidential information is no longer required, it should be deleted according to the company's data-retention procedures.

Portable storage devices such as USB drives should not be used for confidential company information unless specifically approved and appropriately encrypted.

## Remote Work

Employees working remotely are responsible for preventing unauthorized people from viewing confidential company information.

Company devices should not be left unattended in public places.

Employees working in shared spaces should take reasonable precautions to prevent other people from viewing sensitive information on their screens.

Printed documents containing confidential information should not be left in public or shared areas.

Employees should use company-approved communication and file-sharing tools when working remotely.

## API Keys and Secrets

API keys, database passwords, private keys, and other secrets must not be committed to source-code repositories.

Application secrets should be stored in approved environment variables or secrets-management systems.

Secrets must not be included in screenshots, documentation, public issue trackers, or chat messages accessible to unauthorized users.

A secret that has accidentally been committed to a repository must be treated as compromised even if the commit is later deleted.

Compromised secrets should be revoked and replaced with new credentials.

## Access Permissions

Employees should have access only to systems and information required for their current responsibilities.

Managers should request removal of unnecessary permissions when an employee changes roles or responsibilities.

Administrative privileges should be used only when required for administrative tasks.

Employees must not attempt to access systems, accounts, or information for which they have not been authorized.

Access to sensitive systems may be reviewed periodically by the IT or security team.

## Security Incidents

Suspected security incidents must be reported as soon as possible.

Events involving stolen credentials, lost company devices, malware, phishing, accidental disclosure of confidential information, or unauthorized access should be reported to the security team within 30 minutes of discovery.

Employees should report incidents to security@bluepeak.example and notify their manager when practical.

Employees should not attempt to hide, destroy, or modify evidence related to a security incident.

If an employee is unsure whether an event qualifies as a security incident, they should report it rather than wait for confirmation.

## Physical Security

Employees must not allow unknown individuals to enter secured office areas using their access credentials.

Company access cards must not be shared with other people.

Lost or stolen access cards should be reported immediately so that they can be disabled.

Confidential documents should not be left unattended in meeting rooms, shared workspaces, or other public areas.

Sensitive paper documents that are no longer required should be disposed of using approved secure-destruction containers.