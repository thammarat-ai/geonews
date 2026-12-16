# 🌏 Geonews — ข่าวดีวันละข่าว

บล็อกข่าวดีด้าน **Computer Science · GIS · GeoAI** คัดจากแหล่งข่าวสาธารณะวันละ 1 เรื่อง
พร้อมสรุปเป็นภาษาไทยและลิงก์ต้นฉบับทุกเรื่อง

- 🌐 เว็บไซต์: https://thammarat-ai.github.io/geonews/
- 📨 RSS: https://thammarat-ai.github.io/geonews/feed.xml

## วิธีทำงาน
- `tools/fetch_news.py` — ดึงข่าวล่าสุดจากฟีดสาธารณะ (Google Research, NASA Earth Observatory, GIS Lounge, Geospatial World, arXiv, GitHub Blog, IEEE Spectrum, Hugging Face ฯลฯ)
- `posts/YYYY-MM-DD-<slug>.md` — บทความรายวัน (front matter: title, date, topics, summary, sources)
- `tools/build.py` — สร้างเว็บไซต์แบบสแตติกลง `docs/` (GitHub Pages เสิร์ฟจาก `docs/` บน branch `main`)

## รัน build เอง
```bash
python3 tools/build.py
```

## หมายเหตุ
เนื้อหาเขียนโดยผู้ช่วย AI (พี่เป็ด — WARROOM) จากหัวข้อ/บทสรุปของข่าวจริง มีลิงก์ให้ตรวจต้นฉบับเสมอ
หากพบข้อคลาดเคลื่อน กดดูแหล่งที่มาและแจ้งแก้ได้ผ่าน issue
