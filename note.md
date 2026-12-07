# DevOps Capstone — Module 1 (Create and Execute Sprint Plans)

Coursera quiz checklist + lab steps สำหรับ Customer Accounts microservice

---

## ก่อนเริ่ม

1. กด **Use this template** จาก starter repo หลักสูตร (อย่า Fork) แล้วตั้งชื่อ repo ว่า `devops-capstone-project`
2. ตั้ง repo เป็น **Public**
3. ผูก repo กับ **GitHub Projects** (Kanban) — หลักสูตรใช้คอลัมน์แบบ lab เช่น New Issues, Icebox, Product Backlog, Sprint Backlog, In Progress, Review, Done

Starter อ้างอิง: [IBM DevOps Capstone on Coursera](https://www.coursera.org/learn/devops-capstone-project)

---

## README.md (โจทย์ Q3)

ใส่รายละเอียดโปรเจกต์ใน README ของ repo (ไม่ใช่ไฟล์นี้) เช่น:

- ชื่อโปรเจกต์: DevOps Capstone — Customer Accounts microservice
- บริบท: REST API สำหรับ create/read/update/delete/list ลูกค้า e-commerce
- ผู้ทำ / GitHub username
- ลิงก์ repo

---

## user-story.md (โจทย์ Q4)

1. สร้าง issue template ใน `.github/ISSUE_TEMPLATE/user-story.md` (Gherkin: Feature Description, Details and Assumptions, Acceptance Criteria)
2. **คัดลอกเนื้อหาเดียวกัน** ไปไว้ที่ root: `user-story.md`
3. Screenshot template ตาม lab (ถ้ามี) — ชื่อตามคำสั่งใน lab

โครง template (ย่อ):

```markdown
## Feature Description:
**As a** ...
**I need** ...
**So that** ...

## Details and Assumptions:
- ...

## Acceptance Criteria:
Given ...
When ...
Then ...
```

---

## 7 User stories (โจทย์ Q5)

สร้าง issue ครบ 7 เรื่อง แล้ววางทั้งหมดใน pipeline **New Issues** ก่อนถ่าย screenshot

| # | ชื่อ issue (ตาม IBM) | Label หลัก |
|---|----------------------|------------|
| 1 | Read an account from the service | `enhancement` |
| 2 | Update an account in the service | `enhancement` |
| 3 | Delete an account from the service | `enhancement` |
| 4 | List all accounts in the service | `enhancement` |
| 5 | Need the Ability to Automate Continuous Integration Checks | `technical debt` |
| 6 | Need to Add Security Headers and CORS Policies | `technical debt` |
| 7 | Containerize microservice using Docker | `technical debt` |

หมายเหตุ: Sprint ถัดไปอาจเพิ่ม Deploy Kubernetes / CD pipeline — **ยังไม่นับใน 7 เรื่องนี้**

**Screenshot:** `planning-userstories-done.jpeg` หรือ `.png` — Kanban แสดง 7 stories ใน **New Issues**

---

## Prioritize — Product Backlog & Icebox (โจทย์ Q6)

ลำดับความสำคัญ (บนลงล่างใน Product Backlog):

**Product Backlog (ทำเร็วก่อน):**

1. Read an account from the service  
2. Update an account in the service  
3. Delete an account from the service  
4. List all accounts in the service  
5. Need the Ability to Automate Continuous Integration Checks  
6. Need to Add Security Headers and CORS Policies  

**Icebox (ทีหลัง):**

7. Containerize microservice using Docker  

(ถ้า lab สลับ CI/Security กับ Docker ใน Icebox ให้ทำตามภาพใน lab — เป้าหมายคือ CRUD อยู่บนสุดของ backlog, deploy/docker อยู่ icebox)

**Screenshot:** `planning-productbacklog-done.jpeg` หรือ `.png`

---

## Label `technical debt` (โจทย์ Q7)

1. Repo → **Settings → Labels** → สร้าง `technical debt` (สีตาม lab ได้)
2. ติด label ให้เรื่อง #5–#7 (เรื่องที่ไม่ใช่ feature CRUD)
3. ตรวจว่า stories พร้อม sprint (มี label ครบตาม lab)

**Screenshot:** `planning-labels-done.jpeg` หรือ `.png` — Kanban เห็น label บนการ์ด

---

## Story points — Sprint 1 (โจทย์ Q8)

สเกล IBM: **3 = S, 5 = M, 8 = L, 13 = XL**

ใส่คะแนนให้ **ทุก story ใน Sprint 1** (สี่เรื่อง CRUD):

| Story | Points | Size |
|-------|--------|------|
| Read an account from the service | 5 | M |
| Update an account in the service | 5 | M |
| Delete an account from the service | 5 | M |
| List all accounts in the service | 8 | L |

ใช้ฟิลด์ **Size** / Story points ของ GitHub Projects ตาม lab

---

## Sprint 1 บน Kanban (โจทย์ Q9)

1. สร้าง/ตั้ง **Sprint 1** (iteration 1 สัปดาห์ ตาม lab)
2. ย้าย 4 stories CRUD จาก Product Backlog → **Sprint Backlog** (หรือคอลัมน์ Sprint 1 ตาม board)
3. เรื่อง CI / Security / Docker ยังอยู่ Product Backlog หรือ Icebox

**Screenshot:** `planning-kanban-done.jpeg` หรือ `.png`

อัปโหลด screenshots ลง repo (โฟลเดอร์ `screenshots/` หรือ root ตาม lab)

---

## Coursera — คำตอบ Quiz

### Q1 — ใช้ starter template, clone, ชื่อ `devops-capstone-project`?

**A:** Yes *(หลังทำครบแล้ว)*

### Q2 — Repo เป็น Public?

**A:** Yes

### Q3 — ตั้ง repo + รายละเอียดใน README.md?

**A:** Yes

### Q4 — สร้าง user story template + เก็บใน `user-story.md`?

**A:** Yes

### Q5 — Product Backlog 7 stories + screenshot `planning-userstories-done`?

**A:** Yes

### Q6 — จัดลำดับ New Issues → Product Backlog / Icebox + `planning-productbacklog-done`?

**A:** Yes

### Q7 — label `technical debt` + `planning-labels-done`?

**A:** Yes

### Q8 — ใส่ story points Sprint นี้ (3/5/8/13)?

**A:** Yes

### Q9 — Sprint 1 บน Kanban + `planning-kanban-done`?

**A:** Yes

### Q10 — URL repo GitHub

**A:** *(วางหลังสร้าง repo — แนวเดียวกับ openshift)*

```text
https://github.com/khankaew/lern-devops-capstone-project
```

แทน `khankaew` ด้วย GitHub username จริงถ้าต่างกัน

---

## Checklist สั้นก่อนส่ง

- [ ] Repo public `lern-devops-capstone-project`
- [ ] README ครบตาม lab
- [ ] `user-story.md` + `.github/ISSUE_TEMPLATE/user-story.md`
- [ ] Issues ครบ 7 เรื่อง
- [ ] 4 screenshots: `planning-userstories-done`, `planning-productbacklog-done`, `planning-labels-done`, `planning-kanban-done`
- [ ] Sprint 1 มี 4 CRUD stories + story points
- [ ] Q10 วาง URL repo