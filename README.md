# 🌍 Klaviyo Luxury Travel CRM — Bidirectional Sync Demo

A working proof-of-concept demonstrating a **bidirectional data synchronization** between a custom CRM database and **Klaviyo** using the latest **v2024 REST API**, built in Python.

This demo was built as part of a technical assessment for a luxury travel business migrating their marketing automation to Klaviyo.

---

## 🚀 What This Demo Does

- ✅ **Pushes 5 luxury travel customer profiles** from a local CRM dataset into Klaviyo with custom nested properties
- ✅ **Tracks a `Booking Confirmed` event** per customer with destination, travel date, booking value, and VIP tier
- ✅ **Pulls profiles back from Klaviyo** into the local system — completing the bidirectional sync loop
- ✅ Uses Klaviyo's **v2024 REST API** with proper revision headers
- ✅ Secure API key handling via `.env` file (never hardcoded)

---

## 📦 Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.x | Core language |
| `requests` | HTTP API calls to Klaviyo |
| `python-dotenv` | Secure environment variable management |
| Klaviyo v2024 REST API | Profile sync, event tracking, data retrieval |

---

## 🗂️ Project Structure

```
klaviyo-demo/
├── klaviyo_sync.py     # Main sync script
├── .env                # API key (not committed to Git)
├── .gitignore          # Excludes .env from version control
└── README.md           # You are here
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/klaviyo-demo.git
cd klaviyo-demo
```

### 2. Create a virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install requests python-dotenv
```

### 4. Add your Klaviyo API key
Create a `.env` file in the root directory:
```
KLAVIYO_API_KEY=pk_your_private_key_here
```

### 5. Run the sync
```bash
python3 klaviyo_sync.py
```

---

## 📊 Sample Output

```
🚀 Starting Klaviyo Sync Demo

📤 Pushing customer profiles...
✅ Profile created: James Hartley (ID: 01KS2Y8K4SHG55TKZEZQ52EWA6)
✅ Profile created: Sofia Marchetti (ID: 01KS2Y8KMXNT2BH3JXTYSBY1NW)
✅ Profile created: Oliver Chen (ID: 01KS2Y8M3XRGVX6A1YD4SC8TMP)
✅ Profile created: Amelia Watson (ID: 01KS2Y8MMG1PV9D6N2N6YP493X)
✅ Profile created: Noah Hassan (ID: 01KS2Y8N802R7QTYSAM4GRFSNF)

📅 Tracking booking events...
🎯 Event tracked: Booking Confirmed for James → Maldives
🎯 Event tracked: Booking Confirmed for Sofia → Santorini
🎯 Event tracked: Booking Confirmed for Oliver → Bora Bora
🎯 Event tracked: Booking Confirmed for Amelia → Amalfi Coast
🎯 Event tracked: Booking Confirmed for Noah → Dubai

📥 Pulled 5 profiles from Klaviyo:
   → James Hartley | james.hartley@example.com
   → Sofia Marchetti | sofia.marchetti@example.com
   → Oliver Chen | oliver.chen@example.com
   → Amelia Watson | amelia.watson@example.com
   → Noah Hassan | noah.hassan@example.com

✅ Demo complete! Check your Klaviyo dashboard.
```

---

## 🏗️ Custom Data Schema

Each customer profile is synced with the following **custom nested properties** — mirroring a real luxury travel CRM schema:

| Property | Example Value | Description |
|---|---|---|
| `vip_tier` | Gold / Platinum / Silver | Customer loyalty tier |
| `preferred_destination` | Maldives | Primary travel destination |
| `next_travel_date` | 2025-08-15 | Upcoming booking date |
| `total_booking_value` | 12500 | Lifetime booking value (USD) |

---

## 🔑 Klaviyo API Endpoints Used

| Endpoint | Method | Purpose |
|---|---|---|
| `/api/profiles/` | POST | Create / update customer profiles |
| `/api/events/` | POST | Track booking events |
| `/api/profiles/` | GET | Pull profiles back (bidirectional) |

All requests use the `revision: 2024-10-15` header to ensure compatibility with Klaviyo's latest API version.

---

## 🔒 Security

- API keys are stored in a `.env` file and loaded via `python-dotenv`
- `.env` is excluded from version control via `.gitignore`
- No credentials are hardcoded anywhere in the source code

---

## 📈 Production Considerations

For a full production implementation (40,000+ records), this architecture would extend to include:

- **Rate limit handling** with exponential backoff
- **Batch processing** using Klaviyo's bulk import endpoints
- **Duplicate detection** and conflict resolution logic
- **Webhook listeners** for real-time Klaviyo → CRM sync
- **Logging & monitoring** for failed sync events
- **Scheduled jobs** (cron / Celery) for automated periodic sync

---

## 👨‍💻 Author

Built by **Muhammad Iqbal** — Backend Engineer specializing in API integrations and CRM data pipelines.
