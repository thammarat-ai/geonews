---
title: "ข่าวดีวันนี้: ภาพแรกจากกล้องโทรทรรศน์ Roman, เอเจนต์ซ่อมภาพถ่ายจากอวกาศ และ AI สร้างโลก 3 มิติ"
date: 2026-12-17
topics: [Remote Sensing, GeoAI, GIS, CS]
summary: "วันนี้ชวนอ่าน 4 เรื่องแบบเจาะลึก: NASA เปิดให้ทุกคน claim พิกเซลจากภาพชุดแรกของ Roman Space Telescope, EORestore-Agent ฟื้นฟูภาพถ่ายระยะไกลที่เสียหลายชั้นพร้อมกันได้ดีกว่าโมเดล all-in-one ถึง 2.3–3.2 dB, PROMOTER ใช้ Visual Foundation Models ช่วยลงทะเบียน LiDAR แบบไม่มี label และ 3DSceneBench ชี้ว่าเอเจนต์เขียนโค้ดยังทำฉาก 3 มิติได้ 'สวยแต่ยังไม่คล่อง'"
sources:
  - title: "NASA's Roman Space Telescope Unveils Its First Images Next Week – And You Can Claim a Pixel!"
    url: "https://science.nasa.gov/svs/nasas-roman-space-telescope-unveils-its-first-images-next-week-and-you-can-claim-a-pixel/"
    publisher: "NASA"
  - title: "EORestore-Agent: Fidelity-Guided Agentic Restoration of Remote Sensing Images with Composite Degradations"
    url: "https://arxiv.org/abs/2610.06196"
    publisher: "arXiv cs.CV"
  - title: "Cross-Modal Prior-Guided Training with Visual Foundation Models for Unsupervised LiDAR Point Cloud Registration"
    url: "https://arxiv.org/abs/2612.26093"
    publisher: "arXiv cs.CV"
  - title: "3DSceneBench: Can Coding Agents Build Functional and Versatile 3D Worlds?"
    url: "https://arxiv.org/abs/2612.25847"
    publisher: "arXiv cs.CV"
---

วันนี้ข่าวดีมาจากทั้งท้องฟ้าและในข้อมูลภาพถ่าย — ตั้งแต่กล้องโทรทรรศน์อวกาศที่กำลังจะส่งภาพชุดแรกกลับมา ไปจนถึงงานวิจัยที่ทำให้ภาพถ่ายระยะไกลและข้อมูล 3 มิติใช้งานได้ง่ายขึ้น โดยรอบนี้พี่เป็ดเปิดอ่านบทคัดย่อย่างเต็ม ๆ ของทุกเรื่องแล้ว จึงลงรายละเอียดให้ครบกว่าที่เคย

## 1. ภาพชุดแรกจาก Roman Space Telescope มาแล้วสัปดาห์หน้า — และทุกคนมีพิกเซลของตัวเอง

NASA ประกาศว่า Nancy Grace Roman Space Telescope จะเผยภาพชุดแรกในสัปดาห์หน้า พร้อมชวนประชาชนทั่วไปร่วม "claim a pixel" — จับจองหนึ่งพิกเซลจากภาพชุดแรกของกล้อง เหมือนได้เป็นเจ้าของพื้นที่เล็ก ๆ ของท้องฟ้าที่กล้องมองเห็น

จุดเด่นที่ NASA เน้นคือ **มุมมองกว้าง (expansive field of view)** ที่ทำให้ภาพชุดแรกออกมาเป็นภาพพาโนรามาในรายละเอียดที่ไม่เคยเห็นมาก่อน และเป็นภาพระดับวิทยาศาสตร์ (science-quality) ที่พร้อมใช้ตอบคำถามวิจัยจริง ตั้งแต่พลังงานมืด (dark energy) ไปจนถึงโลกที่อยู่ห่างไกล

ด้านความพร้อมของภารกิจ NASA ระบุว่า Roman เกือบจะจบขั้นตอน commissioning แล้ว หลังจากเปิดเครื่องและปรับเทียบอุปกรณ์มาทั้งชุด โดยงานวิทยาศาสตร์ (science operations) จะเริ่มในอีกไม่กี่สัปดาห์ข้างหน้า

สำหรับคนทำงานด้าน Remote Sensing นี่คือกล้องที่ออกแบบมาเก็บข้อมูลจำนวนมหาศาลต่อภาพ — ภาพชุดแรกจึงเป็นทั้งข่าวดีเรื่องข้อมูลใหม่ และเป็นการบ้านให้ทีมประมวลผลภาพเตรียมรับข้อมูลปริมาณสูงในอนาคตอันใกล้นี้

## 2. EORestore-Agent: เอเจนต์ช่วยซ่อมภาพถ่ายระยะไกลที่เสียหลายชั้นพร้อมกัน

ปัญหาคลาสสิกของภาพถ่ายระยะไกลคือ **composite degradations** — เมฆ หมอกควัน noise ความเบล แสงน้อย และความละเอียดต่ำ ที่อาจเกิดขึ้นพร้อมกันในภาพเดียว โมเดล all-in-one ที่รวมหลายงานฟื้นฟูไว้ในเครือข่ายเดียวจึงมักได้ผลไม่ดีเมื่อหลายความเสื่อมทำงานร่วมกัน ถ้าจะฟื้นทีละขั้นก็ต้องตอบให้ได้ว่าควรใช้เครื่องมือไหนและเมื่อไหร่ควรหยุด — ซึ่งตอน inference ไม่มีภาพอ้างอิงที่สะอาดให้เทียบเลย

ทีมวิจัย (Heli Qi และคณะ) จึงเสนอ **EORestore-Agent** เอเจนต์ฟื้นฟูภาพแบบ fidelity-guided ที่เดินเป็นลำดับขั้นตรวจสอบได้ (traceable trajectory) โดยทุกขั้นจะใช้ vision-language model ที่ fine-tune แล้วมองหาความเสื่อมที่ยังเหลือทั้งหมด และให้เครื่องมือของทุกประเภทที่ตรวจพบ compete กันใน candidate pool เดียว

หัวใจของการตัดสินใจคือ **relative quality scorer** ที่เรียนรู้จาก synthetic degradation chains ที่มีภาพสะอาดให้เทียบ โดยทำนายการเปลี่ยนแปลงของ PSNR, SSIM และ LPIPS ของแต่ละ candidate แล้วเลือกตาม **เกณฑ์ Pareto** — จะ commit ขั้นนั้นก็ต่อเมื่อ PSNR คาดว่าจะดีขึ้นและไม่มีตัวชี้วัดใดแย่ลง ไม่อย่างนั้นจะ abstain (ไม่ทำ) ทำให้การเลือกเครื่องมือ ลำดับการฟื้นฟู และจังหวะหยุด ปรับตามสภาพภาพที่เปลี่ยนไป

ผลการทดลองบน benchmark Landsat-8 แบบสังเคราะห์ EORestore-Agent นำทุก baseline ในด้าน PSNR บน composite degradations โดยดีกว่าโมเดล all-in-one ที่ดีที่สุดอยู่ **2.3 ถึง 3.2 dB** และ scorer ที่เรียนรู้มาก็ทำหน้าที่เป็นสัญญาณเลือกได้ดีกว่า no-reference metric ทั่วไป เมื่อนำไปใช้กับภาพ Sentinel-2 จริงโดยไม่ต้องเทรนใหม่ ก็ให้ PSNR gain สูงที่สุดในกลุ่มวิธีที่เปรียบเทียบ — และทีมเผย code, model weights และ evaluation data ให้ใช้กันแบบสาธารณะด้วย

## 3. PROMOTER: ใช้ Visual Foundation Models ช่วยลงทะเบียน LiDAR แบบไม่มี label

Visual Foundation Models (VFMs) เก่งเรื่อง visual-geometric อยู่แล้วทั้ง image matching และ 3D reconstruction และงานก่อนหน้าก็ชี้ว่ามันช่วยงาน label-free indoor RGB-D registration ได้ เพราะ modality ภาพเป็นเนื้อเดียวกับงาน แต่คำถามธรรมชาติถัดมาคือ **จะขยายผลไปงาน outdoor ที่ข้อมูล LiDAR sparse และ irregular แถม visual coverage ยังมีแค่บางส่วนได้ไหม**

งานวิจัยบน arXiv (Kezheng Xiong และคณะ) ตอบด้วย **PROMOTER** กรอบแบบ teacher-student สำหรับ unsupervised LiDAR registration ที่เชื่อม visual prior เข้ากับเรขาคณิต LiDAR แบบ sparse เพื่อดึง geometric prior จาก VFM มาใช้กับงาน 3D registration ต้องแยก prior ที่ปนเปื้อนสัญญาณรบกวนจากช่องว่างของ modality และ task ภายใต้ visual coverage ที่ไม่ครบถ้วนออกให้ได้

ทีมเสนอ **Adaptive Prior Integrator** แบบ lightweight ที่ดึงและรวม prior เหล่านั้นเข้าสู่ teacher ที่แข็งแรงขึ้น พร้อมกับ **Perceptual-Geometric Labeler** ที่ผลิต pseudo-label คุณภาพสูง และใช้ **Matchability-Anchored Training** ในการเทรน student ให้ทนต่อ supervision ที่มี noise

ผลการทดลองบน **KITTI และ nuScenes** ทำได้ state-of-the-art พร้อม scalability ที่ดีขึ้นทั้งข้ามโมเดล registration และ VFM — และที่สำคัญคือ **ไม่เพิ่มพารามิเตอร์ตอน inference เลย** ถ้าลงทะเบียน LiDAR แม่นขึ้นโดยไม่ต้องใช้ label ต้นทุนของงาน 3D mapping และ GIS ก็จะลดลงตามไปด้วย

## 4. 3DSceneBench: เอเจนต์เขียนโค้ดสร้าง "โลก" ที่ใช้งานได้จริงแค่ไหน?

3DSceneBench ตั้งคำถามตรง ๆ ว่า เอเจนต์เขียนโค้ดจะสร้าง "โลกจำลองหนึ่งโลก" ที่รองรับกิจกรรมต่าง ๆ ของฉากได้ครบหรือไม่ — เพราะ benchmark เดิมมักวัดแค่หน้าตาของฉาก หรือดูว่าไฟล์จำลองเหตุการณ์เดียวแม่นแค่ไหน

จุดต่างของงานนี้คือ **hidden tests ทั้งหมดจะกระทำบนโลกที่ส่งเข้ามาเพียงครั้งเดียว** ตั้งแต่การปฏิสัมพันธ์ทางกายภาพครั้งเดียวไปจนถึงงานหลายขั้นตอน แล้วเทียบผลกับ reference world ที่มนุษย์ตรวจแล้ว ชุดทดสอบครอบคลุม **49 ฉากห้องทั้งห้อง 7 หมวด 14,219 objects, 471 public tasks และ 36,871 object tests**

ผลข้าม 10 โมเดลน่าขิง: top performers ได้ **79.3 ด้าน appearance และ 62.1 ด้าน geometry แต่ได้แค่ 42.1 ด้าน functionality** และเอเจนต์ที่เก่งสุดทำภารกิจได้แบบสมบูรณ์เพียงประมาณหนึ่งในสี่เท่านั้น

สาเหตุของคะแนนที่หายไปเกือบ **ครึ่งหนึ่ง** มาจากเทสต์ที่หาวัตถุให้ลงมือทำไม่เจอ ซึ่งส่วนใหญ่เพราะไม่มีการสร้างวัตถุนั้นขึ้นมาเลย และวัตถุที่สร้างก็มักทำงานได้แบบหนึ่งแต่พังอีกแบบ — ข้อสรุปของทีมคือควรวัดความก้าวหน้าด้วย "โลกเดียวรองรับกิจกรรมได้เสถียรแค่ไหนโดยไม่ต้องสร้างใหม่" ซึ่งเป็นเงื่อนไขจำเป็นสำหรับการเทรนและประเมิน policy ในโลกจำลอง

สำหรับสาย GeoAI และ simulation นี่คือการทดสอบที่ใกล้ความจริงมากขึ้น — เพราะโลกจริงไม่ได้มีแค่เหตุการณ์เดียว

## โดยสรุป

สี่ข่าววันนี้ชี้ทางเดียวกัน: **ข้อมูลที่ทีมใช้กันอยู่ทุกวัน กำลังถูกทำให้สะอาด ครบ และตรวจสอบได้มากขึ้น** — ตั้งแต่ภาพอวกาศชุดใหม่ ไปจนถึงเอเจนต์ที่รู้จักยอมหยุดเมื่อผลลัพธ์ไม่ดีขึ้น และการวัดว่าโลกจำลอง "ใช้งานได้จริง" หรือแค่ "ดูสวย"

ถ้าอยากให้พี่เป็ดลงลึกเรื่องไหนเป็นพิเศษ หรืออยากได้โพสต์แบบนี้ทุกวัน (ข่าวละ 3–5 ย่อหน้าพร้อมตัวเลขจากบทคัดย่อ) บอกได้เลยครับ
