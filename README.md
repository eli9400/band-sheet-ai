# Band Sheet AI

Band Sheet AI הוא פרויקט לאפליקציה בעברית לניתוח שירים והפקת דפי נגינה עבור להקה.
בשלב זה יש מימוש של העלאת קובץ אודיו וניתוח metadata בסיסי בצד השרת.

## מבנה הפרויקט

- `frontend/` - אפליקציית React Native עם Expo ו-TypeScript
- `backend/` - שירות API בסיסי עם FastAPI
- `backend/storage/audio_uploads/` - נשמרים קבצי האודיו שהועלו

## הרצת ה-Backend

1. היכנסו לתיקיית ה-backend:
   ```bash
   cd backend
   ```
2. צרו סביבה וירטואלית והפעילו אותה:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
3. התקינו תלויות:
   ```bash
   pip install -r requirements.txt
   ```
4. הריצו את השרת:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

## הרצת ה-Frontend (Expo / Android)

1. היכנסו לתיקיית ה-frontend:
   ```bash
   cd frontend
   ```
2. התקינו תלויות:
   ```bash
   npm install
   ```
3. עדכנו את כתובת ה-API בקובץ:
   - `frontend/src/config/api.ts`
   - חשוב להשתמש ב-IP מקומי של המחשב (לדוגמה: `http://10.0.0.23:8000`) ולא ב-`localhost`
4. הפעילו את Expo:
   ```bash
   npx expo start
   ```
5. להרצה ישירה על Android:
   ```bash
   npx expo start --android
   ```

## בדיקת העלאת קובץ וניתוח metadata

1. ודאו שה-backend רץ.
2. פתחו את האפליקציה באנדרואיד דרך Expo.
3. לחצו על `בחר שיר לניתוח` ובחרו קובץ אודיו מהמכשיר.
4. האפליקציה תציג סטטוסים בעברית:
   - `מעלה קובץ...`
   - `הקובץ הועלה בהצלחה`
   - `שגיאה בהעלאת הקובץ`
5. לאחר הצלחה יוצגו נתוני metadata בסיסיים של הקובץ.
6. הקובץ יישמר בצד השרת בתיקייה:
   - `backend/storage/audio_uploads`

## Endpoints

- `GET /health`
- `POST /api/upload-audio`
  - שדה form-data: `audio_file`
  - מתקבלים רק קבצים מסוג `audio/*`
  - דוגמת תשובה מוצלחת:
    ```json
    {
      "success": true,
      "filename": "...",
      "original_filename": "...",
      "audio_info": {
        "duration_seconds": 0,
        "bitrate": 0,
        "sample_rate": 0,
        "channels": 0,
        "file_size_mb": 0,
        "mime_type": "audio/mpeg"
      }
    }
    ```

## מצב הפרויקט

הפרויקט נמצא בשלבי פיתוח ראשוניים.
כרגע אין מימוש ל-AI, Whisper, Redis, Celery או מסד נתונים.
