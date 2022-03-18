# How to Run

Step 1: Rename the `.env.sample` file to `.env` and set the variables.  
Step 2: Build the Docker containers (you will need Docker & Docker Compose installed and running)

```
docker-compose up -d --build
```

Step 2: Update Django database migration scripts using this command:

```
docker-compose exec api python3 manage.py makemigrations
```

Step 4: Migrate the Django database using this command:

```
docker-compose exec api python3 manage.py migrate 
```

Step 6: Collect Django Static files using this command:

```
docker-compose exec api python3 manage.py collectstatic
```

Step 7: Create a superuser:

```
docker-compose exec api python3 manage.py createsuperuser
```

Step 8: Visit these links: 

- [http://127.0.0.1:8000](http://127.0.0.1:8000) - for the main Django App  
- [http://127.0.0.1:8000/admin](http://127.0.0.1:8000/admin) - for the Django Admin App (use the credentials of the superuser you've create earlier)  
- [http://127.0.0.1:5556](http://127.0.0.1:5556) - to open [Flower](https://flower.readthedocs.io/en/latest/) a web based tool for monitoring and administrating Celery clusters.
- [http://127.0.0.1:1234](http://127.0.0.1:1234) - to open PG admin
- [http://127.0.0.1:4444](http://127.0.0.1:4444) - to open Selenium Hub

---

Note: To restart a container type this command:

```
docker-compose restart <container_name>
```

Ref: https://docs.docker.com/compose/reference/restart/