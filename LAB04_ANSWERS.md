# Lab 04 คำตอบกลุ่ม (ทีม 5)

## Q0 ตารางบทบาท
1. ชวัลวิทย์ 054 (`chawanwit-054`) — Maintainer — ฟีเจอร์ `modulo(a, b)` / `feature/modulo` — ผู้ review: ณรงค์ฤทธิ์
2. ณรงค์ฤทธิ์ (`beamj30112548-beep`) — Scribe / Tester — ฟีเจอร์ `average(numbers)` / `feature/average` — ผู้ review: บุญพฤทธิ์
3. บุญพฤทธิ์ (`jackotheii-prog`) — Developer — ฟีเจอร์ `factorial(n)` / `feature/factorial` — ผู้ review: ณรงค์ฤทธิ์

## Q1.1 ... Q6.2

Q1.1 การเพิ่มเพื่อนเป็น Collaborator ต่างจากการให้เพื่อน Fork repository อย่างไร แบบใดเหมาะกับทีมภายในองค์กร
ตอบ : การเพิ่มเป็น Collaborator คือการให้สิทธิ์แก้ไขโปรเจกต์ต้นฉบับโดยตรง 
ส่วนการ Fork คือการคัดลอกโปรเจกต์ไปไว้ในบัญชีส่วนตัวเพื่อแก้ไขแยกต่างหาก และรูปแบบที่เหมาะกับทีมภายในองค์กรคือ การเพิ่มเป็น Collaborator

Q2.1 วางข้อความ error ที่ได้ และอธิบายว่าทำไมทีม DevOps จึงห้าม push ตรงเข้า main แม้ผู้ push จะเป็นเจ้าของ repository
ตอบ : 
remote: error: GH013: Repository rule violations found for refs/heads/main.
remote: - Changes must be made through a pull request.
! [remote rejected] main -> main (push declined due to repository rule violations)

เหตุผลที่ทีม DevOps จึงห้าม push ตรงเข้า main แม้ผู้ push จะเป็นเจ้าของ:
1. บังคับให้มีการตรวจสอบโค้ด (Code Review): การสร้าง Pull Request บังคับให้มีคนอื่นในทีมช่วยตรวจดูโค้ดก่อนรวม (Merge) ช่วยดักจับบั๊ก ช่องโหว่ความปลอดภัย หรือตรรกะที่ผิดพลาด ซึ่งเจ้าของโค้ดเองอาจมองข้ามไป
2. รันระบบทดสอบอัตโนมัติ (CI/CD Checks): กฎของ Ruleset มักผูกไว้กับระบบ CI/CD เช่น ต้องรัน Unit Test, Linter หรือ Build ให้ผ่านทั้งหมดก่อนปุ่ม Merge จะกดได้ หาก push ตรงเข้าไป โค้ดที่พังอาจหลุดขึ้นระบบจริง (Production) ทันที

Q3.1 Pull Request ต่างจากการสั่ง git merge ในเครื่องตัวเองอย่างไร ระบุสิ่งที่ PR ให้ทีมแต่ git merge ไม่ให้ อย่างน้อย 2 ข้อ
ตอบ : การสั่ง git merge ในเครื่องตัวเองคือการรวมโค้ดแบบทันทีในเครื่อง local ของเราเอง ส่วน Pull Request (PR) บนแพลตฟอร์มอย่าง GitHub คือการเปิดคำขอให้ทีมช่วยตรวจสอบและอนุมัติบน remote ก่อนรวมเข้า branch หลัก
1. พื้นที่ Code Review และถกเถียงโค้ดแบบเป็นจุด — ทีมสามารถคอมเมนต์บรรทัดโค้ด ชี้จุดบั๊ก เสนอวิธีแก้ และคุยรายละเอียดการเปลี่ยนแปลงได้ก่อนโค้ดเข้า branch หลัก ในขณะที่ git merge ในเครื่องทำรวมโค้ดเลยโดยไม่มีวงตรวจทานร่วมกัน
2. ด่านตรวจอัตโนมัติและการควบคุมสิทธิ์ก่อนรวม — PR เชื่อมกับระบบตรวจเช็กอัตโนมัติ (เช่น รันเทสต์หรือเช็กคุณภาพโค้ด) และกติกาการอนุมัติของทีมก่อนกด merge ส่วน git merge ในเครื่องทำได้ทันทีตามสิทธิ์เครื่องของเราเอง

Q4.1 คัดลอก comment ที่กลุ่มเขียนใน review มา 2 ตัวอย่าง และบอกว่าผู้เขียนแก้อะไรตาม comment นั้น
ตอบ : 
ตัวอย่างที่ 1 (PR #3 feature/factorial) : ณรงค์ฤทธิ์ (`beamj30112548-beep`) Request changes แจ้งว่ามีฟังก์ชัน `factorial` ซ้ำกันใน `calculator.py` และยังขาดเทสต์กรณี `factorial(0)` ช่วยลบฟังก์ชันที่ซ้ำและเพิ่มเทสต์กรณี edge case ด้วย
ผู้เขียนแก้ตามผู้รีวิวโดย : บุญพฤทธิ์ (`jackotheii-prog`) ลบฟังก์ชัน `factorial` ที่ซ้ำออกและเพิ่ม unit test สำหรับ `factorial(0)` ใน `test_calculator.py`

ตัวอย่างที่ 2 (PR #1 feature/modulo) : ณรงค์ฤทธิ์ (`beamj30112548-beep`) comment ขอให้เพิ่มเทสต์กรณีหารด้วยศูนย์ `assertRaises(ValueError)` ใน `test_modulo`
ผู้เขียนแก้ตามผู้รีวิวโดย : ชวัลวิทย์ (`chawanwit-054`) เพิ่ม unit test กรณีหารด้วยศูนย์ใน `test_calculator.py` (commit `5d49ebc`)

Q4.2 ผู้เขียน PR กด Approve PR ของตัวเองได้หรือไม่ ทำไม GitHub จึงออกแบบแบบนั้น
ตอบ : ไม่ได้
1. ลดอคติและเพิ่มความเที่ยงตรง (Code Review): การให้คนอื่นช่วยตรวจโค้ดช่วยให้มองเห็นจุดบกพร่อง (Bug) หรือมุมมองที่ผู้เขียนอาจมองข้ามไป
2. ป้องกันการเผลอทำหรือฝืนนำโค้ดเข้าสาขาหลัก: ลดความเสี่ยงที่โค้ดผิดพลาดหรือยังไม่พร้อมจะถูก merge เข้าสาขาสำคัญ เช่น main หรือ develop

Q5.1 ทำไมจึงเกิด conflict ทั้งที่แต่ละคนเขียนฟังก์ชันคนละตัว ระบุบรรทัดที่ชนกัน
ตอบ : เกิด conflict ได้เพราะ Git มองการเปลี่ยนแปลงเป็น "ช่วงบรรทัด (Hunk)" ไม่ได้มองโครงสร้างของฟังก์ชัน แม้จะเขียนคนละฟังก์ชันหรือคนละส่วน แต่ถ้าตำแหน่งของโค้ดอยู่ติดกันหรือทับซ้อนกันในไฟล์เดียวกัน Git จะตัดสินใจไม่ได้ว่าควรเอาโค้ดของใครไว้ก่อนหรือหลัง
ในงานของกลุ่ม 5 เกิด conflict ที่ไฟล์ `README.md` (PR #4 `feature/conflict-a` และ PR #5 `feature/conflict-b`) เพราะทั้งสอง branch แก้ไขและเพิ่มข้อความที่บรรทัดท้ายไฟล์ตำแหน่งเดียวกัน

Q5.2 ถ้าผู้แก้ conflict เลือกเก็บแค่โค้ดของตนเองแล้ว push ทีมจะรู้ได้อย่างไร และในสัปดาห์ที่ 5 CI จะช่วยจับปัญหานี้ได้อย่างไร
ตอบ : ทีมจะรู้ได้จากแท็บ `Files changed` ของ PR ตอนทำ Code Review (จะเห็นแถบสีแดงที่โค้ดของเพื่อนถูกลบหายไป) หรือตอน Tester ดึงโค้ดไปรันเทสต์แล้วพบว่าเทสต์ของฟังก์ชันเพื่อนหายไปหรือพัง
ในสัปดาห์ที่ 5 ระบบ CI (GitHub Actions) จะช่วยรัน unit test อัตโนมัติทุกครั้งที่มีการ push หากโค้ดหรือฟังก์ชันของเพื่อนถูกลบไปจนทำให้เกิด import error หรือเทสต์ไม่ผ่าน CI จะแจ้งสถานะสีแดงและล็อกไม่ให้ merge

Q5.3 เสนอวิธีทำงานที่ช่วยลด conflict อย่างน้อย 2 วิธี (เชื่อมกับ Trunk-based Development ในสไลด์)
ตอบ : 
1. ซอยงานย่อยและ Merge เข้า Branch หลักบ่อย ๆ: แบ่งฟีเจอร์ใหญ่เป็นชิ้นเล็ก ๆ ที่ทำเสร็จใน 1–2 วัน แล้วรีบ merge กลับเข้ากิ่งหลัก (main / trunk) ทำให้โค้ดไม่ค้างแยกกันนานจนบรรทัดโค้ดคลาดเคลื่อนกันมาก
2. ใช้ Feature Flags (Feature Toggle) ซ่อนงานที่ยังไม่เสร็จ: ผสานโค้ดฟีเจอร์ใหม่เข้ากิ่งหลักได้ทันทีโดยปิดสวิตช์ไว้ก่อน ไม่ต้องรอให้ฟีเจอร์เสร็จสมบูรณ์หรือรอวันปล่อยเวอร์ชัน จึงไม่ต้องเก็บ branch ไว้ยาว ๆ และลดโอกาส conflict ตอนรวมโค้ดก้อนใหญ่

Q6.1 วางผล git log --oneline --graph --all และ git shortlog -sn HEAD หลัง merge PR ทั้งหมดและออก Release แล้ว
ตอบ : 
$ git log --oneline --graph --all
*   653ce89 (HEAD -> main, origin/main, origin/HEAD) Merge pull request #5 from chawanwit-054/feature/conflict-b
|\
| *   c07a845 (origin/feature/conflict-b) Merge branch 'main' into feature/conflict-b
| |\
| |/
|/|
* | d34a79b Merge pull request #4 from chawanwit-054/feature/conflict-a
|\ \
| * | 07bd8ff (origin/feature/conflict-a, feature/conflict-a) docs: อัปเดต README จาก branch A
|/ /
* | a5ed744 (feature/conflict-b) docs: อัปเดต README จาก branch B
|/
*   d929fc3 Merge pull request #3 from chawanwit-054/feature/factorial
|\
| * bd9f51a fix: ลบ factorial ที่ซ้ำ และเพิ่มเทสต์กรณี factorial(0)
| * d025e66 feat: เพิ่มฟังก์ชัน factorial พร้อมเทสต์
|/
*   d7258b9 Merge pull request #2 from chawanwit-054/feature/average
|\
| * 1ecb6ad feat: เพิ่มฟังก์ชัน average พร้อมเทสต์
|/
*   f7e3165 Merge pull request #1 from chawanwit-054/feature/modulo
|\
| * 5d49ebc (origin/feature/modulo) test: เพิ่มเทสต์กรณีหารด้วยศูนย์ใน modulo
| * 04938fa feat: เพิ่มฟังก์ชัน modulo พร้อมเทสต์
|/
* 07b1394 chore: เริ่มโปรเจกต์จากโค้ด Lab 03

$ git shortlog -sn HEAD
     8  chawanwit-054
     3  beamj30112548-beep
     2  jackotheii-prog
     1  Narongrit-020

Q6.2 ในสัปดาห์ที่ 5 จะเพิ่ม GitHub Actions รันเทสต์ทุก PR และตั้ง Ruleset ข้อ "Require status checks to pass" ขั้นตอนใดในแล็บนี้ที่ CI จะทำแทนคนได้ และขั้นตอนใดที่ยังต้องใช้คน review
ตอบ : 
ขั้นตอนที่ CI ทำแทนคนได้:
1. รันเทสต์อัตโนมัติทุก PR: สั่งรัน unit test, integration test หรือชุดทดสอบที่ตั้งไว้ทันทีเมื่อเปิดหรืออัปเดต Pull Request
2. ตรวจคุณภาพโค้ดและบิลด์: รัน lint, type-check หรือ build เพื่อเช็กว่าโค้ดไม่พังและประกอบร่างได้จริง
3. รายงานสถานะและล็อก: แสดงผลเขียว/แดง/เหลืองและรายละเอียด log ในแท็บ Checks และหน้า PR ให้เห็นชัดว่าจุดไหนพัง

ขั้นตอนที่ยังต้องใช้คน review:
1. การตรวจตรรกะทางธุรกิจว่าโค้ดทำงานตรงกับโจทย์และความต้องการจริงหรือไม่
2. ความอ่านง่ายของโค้ด การตั้งชื่อฟังก์ชัน/ตัวแปร และโครงสร้างการออกแบบโปรแกรม
3. ความครอบคลุมของ test case (edge cases) ที่อาจตกหล่น