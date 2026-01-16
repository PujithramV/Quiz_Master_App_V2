This is the MAD-II Project : Quiz Master APP V2

Check the "About.txt" in each version of the folder to know the work done to the App

V13 is the final App - integrated with Redis Cache...

Make sure you've 'pip' installed 'redis' and also redis-server in your terminal to make the app run ; Vue integration, etc... necessary installation libraries are required...
All the App Dev. has been done in the local environment...

Installation Configs :
pip install flask

pip install flask-restful

pip install flask-security

pip install flask-caching

pip install flask-mail

pip install redis

pip install flask-sqlalchemy

pip install flask-cors

To run Celery :  python -m celery -A routes.tasks.celery worker --loglevel=info -P gevent in the app.py directory folder
To run Redis : Run the "redis-server.exe" file after installing it (sep.)
If there's any other missing, import / install acoordingly

Installation of Vue Node-Modules:
1) npm create vue@latest
2) set the target project directory : "frontend"
3) then it'll ask for features : select |Pinia| & |Router|
4) then follow the remaining parts accordingly mentioned
