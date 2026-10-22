# Flask Contact Manager / Guestbook
A small Flask app for storing contacts (or guestbook messages) with a list page, search, add, edit, and delete. Built as a learning project to practice routes, templates, forms, and a database.

## Goals
- Understand the request/response cycle in Flask
- Practice CRUD (Create, Read, Update, Delete) with a real database
- Use Jinja templates with a shared base layout
- Finish a complete, working project you can extend

## Roadmap (extend it yourself)
1. Reject duplicate emails
2. Pagination with `Contact.query.paginate(...)`
3. Login so only you can edit or delete (Flask-Login)
4. Flask-WTF for form handling and CSRF protection
5. Split into a package with Blueprints
6. Deploy (Render, Railway, or PythonAnywhere)

## Tips
- Type the code yourself instead of pasting it.
- Build one route at a time and test it before moving on.
- Keep `debug=True` while developing. Turn it off in production.
- Change `SECRET_KEY` before deploying, and keep it out of version control.