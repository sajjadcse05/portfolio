# Md Sajjad Hossain – Portfolio

My personal portfolio website, built with Django.

## Run it on your PC
```
pip install -r requirements.txt
python manage.py runserver
```
Open http://localhost:8000. Edit your content at http://localhost:8000/admin.

## Update the live site (Vercel)
1. Change your content in `/admin` on your PC.
2. Copy it into the live database (this leaves out your password and messages):
   ```
   python manage.py build_site_db
   ```
3. Commit and push to GitHub. Vercel redeploys automatically.
