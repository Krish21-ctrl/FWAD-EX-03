# Student Records CRUD Application

## Aim
To develop a simple CRUD (Create, Read, Update, Delete) web application using Django and HTML to manage student records.

## How to run
```
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Open http://127.0.0.1:8000/

## Operations
| Operation | URL |
|---|---|
| Create | /add/ |
| Read | / |
| Update | /update/<id>/ |
| Delete | /delete/<id>/ |

## Output Screenshots
### Empty list
![Empty list](screenshots/1_home.png)
### Add student
![Add](screenshots/2_add.png)
### View students
![Read](screenshots/3_view.png)
### Update student
![Update](screenshots/4_update.png)
### After update
![Updated](screenshots/5_updated.png)
### Delete confirmation
![Delete](screenshots/6_delete.png)
### After delete
![Deleted](screenshots/7_deleted.png)
