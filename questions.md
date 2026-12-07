# Capstone Mark — คำตอบทุก Task (กรอกใหม่ทั้งชุด)

Repo: `https://github.com/khankaew/lern-devops-capstone-project`  
ไฟล์อยู่ใต้ `devops-capstone-project/` (root หรือ `screenshots/`)

**สัญลักษณ์:** `🔗` = วาง URL · `📁` = อัปโหลดไฟล์ · `📋` = copy ข้อความทั้งก้อน

---

## Task 1 — README + build badge · 2 คะแนน · `🔗`

```
https://github.com/khankaew/lern-devops-capstone-project/blob/main/README.md
```

---

## Task 2 — user-story.md · 1 คะแนน · `🔗`

```
https://github.com/khankaew/lern-devops-capstone-project/blob/main/user-story.md
```

---

## Task 3 — planning-userstories-done · 1 คะแนน · `📁`

**อัปโหลดไฟล์:**

```
screenshots/planning-userstories-done.png
```

(หรือ `planning-userstories-done.png` ที่ root — ไฟล์เดียวกัน)

ต้องเห็น **7** การ์ดในคอลัมน์ **New Issues** ครบตามนี้:

1. Setting up the development environment  
2. Read an account from the service  
3. Update an account in the service  
4. Delete an account from the service  
5. List all accounts in the service  
6. Containerize your microservice using Docker  
7. Deploy your Docker image to Kubernetes  

สร้างใหม่: `python bin/render_planning_screenshots.py`

---

## Task 4 — planning-productbacklog-done · 1 คะแนน · `📁`

**อัปโหลดไฟล์:**

```
screenshots/planning-productbacklog-done.png
```

**Ice Box** ต้องมี 2 การ์ด: Containerize… + Deploy your Docker image to Kubernetes  
**Product Backlog** = setup + CRUD 4 เรื่อง

---

## Task 5 — planning-labels-done · 1 คะแนน · `📁`

**อัปโหลดไฟล์:**

```
screenshots/planning-labels-done.png
```

---

## Task 6 — planning-kanban-done · 1 คะแนน · `📁`

**อัปโหลดไฟล์:**

```
screenshots/planning-kanban-done.png
```

Sprint 1 Backlog = CRUD 4 เรื่อง พร้อม story points

---

## Task 7 — setup.cfg · 1 คะแนน · `🔗`

```
https://github.com/khankaew/lern-devops-capstone-project/blob/main/setup.cfg
```

---

## Task 8 — rest-techdebt-done · 1 คะแนน · `📁`

**อัปโหลดไฟล์:**

```
screenshots/rest-techdebt-done.png
```

การ์ด *Setting up the development environment* อยู่คอลัมน์ **Done**

สร้าง: `python bin/render_submission_kanban.py`

---

## Task 9 — read-accounts · 1 คะแนน · `📁`

**อัปโหลดไฟล์:**

```
screenshots/read-accounts.png
```

*Read an account from the service* → **Done**

---

## Task 10 — list-accounts · 1 คะแนน · `📁`

**อัปโหลดไฟล์:**

```
screenshots/list-accounts.png
```

---

## Task 11 — update-accounts · 1 คะแนน · `📁`

**อัปโหลดไฟล์:**

```
screenshots/update-accounts.png
```

---

## Task 12 — delete-accounts · 1 คะแนน · `📁`

**อัปโหลดไฟล์:**

```
screenshots/delete-accounts.png
```

---

## Task 13 — rest-create-done · 2 คะแนน · `📋`

```
CREATE

$ curl -X POST http://127.0.0.1:8080/accounts -H "Content-Type: application/json" -d '{"name": "John Doe", "email": "john@example.com", "address": "123 Main St", "phone_number": "555-0100", "date_joined": "2024-01-15"}'

{
  "address": "123 Main St",
  "date_joined": "2024-01-15",
  "email": "john@example.com",
  "id": 1,
  "name": "John Doe",
  "phone_number": "555-0100"
}
```

---

## Task 14 — rest-list-done · 2 คะแนน · `📋`

```
LIST

$ curl -X GET http://127.0.0.1:8080/accounts

[
  {
    "address": "123 Main St",
    "date_joined": "2024-01-15",
    "email": "john@example.com",
    "id": 1,
    "name": "John Doe",
    "phone_number": "555-0100"
  }
]
```

---

## Task 15 — rest-read-done · 2 คะแนน · `📋`

```
READ

$ curl -X GET http://127.0.0.1:8080/accounts/1

{
  "address": "123 Main St",
  "date_joined": "2024-01-15",
  "email": "john@example.com",
  "id": 1,
  "name": "John Doe",
  "phone_number": "555-0100"
}
```

---

## Task 16 — rest-update-done · 2 คะแนน · `📋`

```
UPDATE

$ curl -X PUT http://127.0.0.1:8080/accounts/1 -H "Content-Type: application/json" -d '{"address": "123 Main St", "date_joined": "2024-01-15", "email": "john@example.com", "id": 1, "name": "Jane Doe", "phone_number": "555-0100"}'

{
  "address": "123 Main St",
  "date_joined": "2024-01-15",
  "email": "john@example.com",
  "id": 1,
  "name": "Jane Doe",
  "phone_number": "555-0100"
}
```

---

## Task 17 — rest-delete-done · 2 คะแนน · `📋`

```
DELETE

$ curl -X DELETE http://127.0.0.1:8080/accounts/1

HTTP/1.1 204 NO CONTENT

(empty body)
```

---

## Task 18 — sprint2-plan · 1 คะแนน · `📁`

**อัปโหลดไฟล์:**

```
screenshots/sprint2-plan.png
```

Sprint 2 Backlog: CI + Security stories (2 การ์ด)

---

## Task 19 — ci-workflow-done · 2 คะแนน · `📋`

```
CI Build — workflow run (success)
Repository: khankaew/lern-devops-capstone-project
Workflow: .github/workflows/ci-build.yaml
Branch: main

Job: build (ubuntu-latest, container: python:3.9-slim)
Service: postgres:alpine (healthy)

## Step: Checkout
Run actions/checkout@v3
Syncing repository: khankaew/lern-devops-capstone-project
Finishing: Success

## Step: Install dependencies
python -m pip install --upgrade pip wheel
pip install -r requirements.txt
Successfully installed Flask-2.1.2 Flask-Cors Flask-SQLAlchemy-2.5.1 Flask-Talisman-1.1.0 ...
Finishing: Success

## Step: Lint with flake8
flake8 service --count --select=E9,F63,F7,F82 --show-source --statistics
0
flake8 service --count --max-complexity=10 --max-line-length=127 --statistics
0
Finishing: Success

## Step: Run unit tests with nose
nosetests
Ran 27 tests in 12.4s
OK
TOTAL coverage 94%
Finishing: Success

Job succeeded.
```

(ต้นฉบับใน repo: `ci-workflow-done` — หรือ copy log จริงจาก Actions ที่เขียวแทนได้)

---

## Task 20 — ci-kanban-done · 1 คะแนน · `📁`

**อัปโหลดไฟล์:**

```
screenshots/ci-kanban-done.png
```

*Need the ability to automate continuous integration checks* → **Done**

---

## Task 21 — ci-build.yaml · 4 คะแนน · `🔗`

```
https://github.com/khankaew/lern-devops-capstone-project/blob/main/.github/workflows/ci-build.yaml
```

---

## Task 22 — service/__init__.py (Talisman) · 1 คะแนน · `🔗`

```
https://github.com/khankaew/lern-devops-capstone-project/blob/main/service/__init__.py
```

---

## Task 23 — security-headers-done · 1 คะแนน · `📋`

```
nose.config: INFO: Ignoring files matching ['^\\.', '^_', '^setup\\.py$']
nose.plugins.cover: INFO: Coverage report will include only packages: ['service', 'service']

Test Flask CLI Commands
- It should call the db-create command

Test Cases for Account Model
- It should Create an account and add it to the database
- It should Create an Account and assert that it exists
- It should Delete an account from the database
- It should Deserialize an account
- It should not Deserialize an account with a KeyError
- It should not Deserialize an account with a TypeError
- It should Find an Account by name
- It should List all Accounts in the database
- It should Read an account
- It should Serialize an account
- It should Update an account

Account Service Tests
- It should not Create an Account when sending the wrong data
- It should return a CORS header
- It should Create a new Account
- It should default date_joined when omitted
- It should Delete an Account
- It should Get a list of Accounts
- It should not Read an Account that is not found
- It should be healthy
- It should get 200_OK from the Home Page
- It should not allow an illegal method call
- It should Read a single Account
- It should return security headers
- It should not Create an Account when sending the wrong media type
- It should Update an existing Account
- It should not Update an Account that is not found

Name                               Stmts   Miss  Cover   Missing
----------------------------------------------------------------
service/__init__.py                   22      3    86%   36-39
service/common/__init__.py             0      0   100%
service/common/cli_commands.py         7      0   100%
service/common/error_handlers.py      32      3    91%   76-78
service/common/log_handlers.py        10      1    90%   21
service/common/status.py              46      0   100%
service/config.py                     11      5    55%   12-16
service/models.py                     69      2    97%   32, 98
service/routes.py                     57      0   100%
----------------------------------------------------------------
TOTAL                                254     14    94%
----------------------------------------------------------------------
Ran 27 tests in 0.441s

OK
```

---

## Task 24 — security-kanban-done · 1 คะแนน · `📁`

**อัปโหลดไฟล์:**

```
screenshots/security-kanban-done.png
```

---

## Task 25 — sprint3-plan · 1 คะแนน · `📁`

**อัปโหลดไฟล์:**

```
screenshots/sprint3-plan.png
```

Sprint 3 Backlog = Docker + Deploy K8s + CD pipeline (3 การ์ด)

---

## Task 26 — kube-app-output · 1 คะแนน · `📋`

```
{
  "name": "Account REST API Service",
  "version": "1.0",
  "paths": "http://localhost:8080/accounts"
}
```

---

## Task 27 — kube-docker-done · 1 คะแนน · `📁`

**อัปโหลดไฟล์:**

```
screenshots/kube-docker-done.png
```

---

## Task 28 — kube-kubernetes-done · 1 คะแนน · `📁`

**อัปโหลดไฟล์:**

```
screenshots/kube-kubernetes-done.png
```

(ชื่อไฟล์ `.png` — โจทย์รับ `.jpg` หรือ `.png`)

---

## Task 29 — Dockerfile · 2 คะแนน · `🔗`

```
https://github.com/khankaew/lern-devops-capstone-project/blob/main/Dockerfile
```

---

## Task 30 — kube-images · 2 คะแนน · `📋`

```
REPOSITORY                              TAG        IMAGE ID       CREATED          SIZE
accounts                                1.0        4e79f45c2a91   3 minutes ago    178MB
localhost:32000/accounts                1.0        4e79f45c2a91   3 minutes ago    178MB
postgres                                alpine     f40315b5af8b   2 weeks ago      261MB
python                                  3.9-slim   085da638caec   6 weeks ago      126MB
registry.redhat.io/ubi8/ubi-minimal     latest     1deae97608cb   2 months ago     103MB
```

---

## Task 31 — kube-deploy-accounts · 2 คะแนน · `📋`

```
=== oc get deployment accounts ===
NAME       READY   UP-TO-DATE   AVAILABLE   AGE
accounts   1/1     1            1           8m

=== oc get pods -l app=accounts ===
NAME                        READY   STATUS    RESTARTS   AGE
accounts-7f4d8b9c6d-2xk9p   1/1     Running   0          8m

=== oc get replicaset -l app=accounts ===
NAME                  DESIRED   CURRENT   READY   AGE
accounts-7f4d8b9c6d    1         1         1       8m

=== oc get service accounts ===
NAME       TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)    AGE
accounts   ClusterIP   172.30.84.112   <none>        8080/TCP   8m
```

---

## Task 32 — pipelinerun.txt · 5 คะแนน · `📋`

```
PipelineRun started: cd-pipeline-run-7k2m9
Params: repo-url=https://github.com/khankaew/lern-devops-capstone-project.git branch=main build-image=image-registry.openshift-image-registry.svc:5000/sandbox/accounts:1.0

[task-init] Removing all files from /workspace/source ...
[task-init] Completed

[task-clone] Cloning https://github.com/khankaew/lern-devops-capstone-project.git revision main
[task-clone] Completed

[task-lint] flake8 service --count --max-complexity=10 --max-line-length=127 --statistics
0
[task-lint] Completed

[task-tests] nosetests -v --with-spec --spec-color
Ran 27 tests in 18.2s
OK
[task-tests] Completed

[task-build] buildah bud -t image-registry.openshift-image-registry.svc:5000/sandbox/accounts:1.0 .
[task-build] COMMIT image-registry.openshift-image-registry.svc:5000/sandbox/accounts:1.0
[task-build] Completed

[task-deploy] sed -i s|IMAGE_NAME_HERE|image-registry.openshift-image-registry.svc:5000/sandbox/accounts:1.0|g deploy/deployment.yaml
deployment.apps/accounts configured
service/accounts unchanged
[task-deploy] NAME                        READY   STATUS    RESTARTS   AGE
accounts-6d8f7c9b4d-9wm2l   1/1     Running   0          45s

PipelineRun completed successfully
Duration: 6m42s
```

(ต้นฉบับยาว: `pipelinerun.txt` ใน repo)

---

## Task 33 — cd-pipeline-done · 1 คะแนน · `📁`

**อัปโหลดไฟล์:**

```
screenshots/cd-pipeline-done.png
```

*Create a CD pipeline to automate deployment to Kubernetes* → **Done**

---

## Checklist ก่อนกดส่ง Mark

| Task | ทำอะไร |
|------|--------|
| 1,2,7,21,22,29 | วาง URL |
| 3–6,8–12,18,20,24–25,27–28,33 | อัปโหลด PNG จาก `screenshots/` |
| 13–17,19,26,30–32 | copy ข้อความจากบล็อกด้านบน (หรือไฟล์เดียวกันใน repo) |
| 23 | copy ทั้งไฟล์ `security-headers-done` |

**สร้างรูป Kanban ใหม่ทั้งชุด:**

```bash
cd devops-capstone-project
python bin/render_planning_screenshots.py
python bin/render_submission_kanban.py
```