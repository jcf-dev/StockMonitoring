# First Setup

1. Run `pip install pipenv` to download and install the program to create the python virtual environment.  
2. Run `pipenv install` on the project's root directory to install and initialize the project's Python virtual environment.  
3. Locate the `.env.sample` file and set the environment variables, especially the `SECRET_KEY` variable. You can generate a secure random secret key by running `generate_secret_key.py` script found at the project's root directory.  

# How to Run

1. Build the Docker containers (you will need Docker & Docker Compose installed and running)

```
docker-compose up -d --build
```

2. Update Django database migration scripts using this command:

```
docker-compose exec api python3 manage.py makemigrations
```

3. Migrate the Django database using this command:

```
docker-compose exec api python3 manage.py migrate 
```

4. Collect Django Static files using this command:

```
docker-compose exec api python3 manage.py collectstatic
```

5. Create a superuser:

```
docker-compose exec api python3 manage.py createsuperuser
```
---
Project Links: 

- [http://127.0.0.1:8000](http://127.0.0.1:8000) - for the main Django App  
- [http://127.0.0.1:8000/admin](http://127.0.0.1:8000/admin) - for the Django Admin App (use the credentials of the superuser you've create earlier)  
- [http://127.0.0.1:5556](http://127.0.0.1:5556) - to open [Flower](https://flower.readthedocs.io/en/latest/) a web based tool for monitoring and administrating Celery clusters.
- [http://127.0.0.1:1234](http://127.0.0.1:1234) - to open PG Admin
- [http://127.0.0.1:4444](http://127.0.0.1:4444) - to open Selenium Hub
  
Note: To restart a container type this command:

```
docker-compose restart <container_name>
```

Ref: https://docs.docker.com/compose/reference/restart/