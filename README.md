# How to Run

Step 1: Rename the `.env.sample` file to `.env`  
Step 2: Build the Docker containers (you will need Docker & Docker Compose installed and running)

```
docker-compose up -d --build
```

Step 3: Migrate the Django database using this command:

```
docker-compose exec api python3 manage.py migrate 
```

Step 4: Create a superuser:

```
docker-compose exec api python3 manage.py createsuperuser
```

Step 5: Visit these links: 

- [https://127.0.0.1:8000](https://127.0.0.1:8000) - for the main Django App  
- [https://127.0.0.1:8000/admin](https://127.0.0.1:8000/admin) - for the Django Admin App (use the credentials of the superuser you've create earlier)  
- [https://127.0.0.1:5556](https://127.0.0.1:5556) - to open [Flower](https://flower.readthedocs.io/en/latest/) a web based tool for monitoring and administrating Celery clusters.
- [https://127.0.0.1:1234](https://127.0.0.1:1234) - to open PG admin
- [https://127.0.0.1:4444](https://127.0.0.1:4444) - to open Selenium Hub
