---
name: Read an account from the service
about: Capstone user story
title: "[FEATURE] Read an account from the service"
labels:
  - enhancement
assignees: []
---

## Feature Description:
**Feature**: Read an account from the service

**As a** customer account manager  
**I need** to read an account from the service
**So that** I can see the basic information about a customer.

**As a** frontend developer 
**I need** an additional REST API endpoint
**So that** I can develop a view for the user to see the information about a customer.

<br>
<br>

 ## Details and Assumptions:
 - Someone else already developed the database model and a Python Flask-based REST API with an endpoint to create a customer account.

<br>
<br>

 ## Acceptance Criteria:
1) Acceptance Criteria / Scenario:  
- If I search for a specific customer / call to a REST API endpoint, the corresponding account information is transmitted / displayed (e.g. name and address).
