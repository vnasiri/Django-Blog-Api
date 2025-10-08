build:
	docker compose up --build --remove-orphans
logs:
	docker compose logs
bash:
	docker compose exec -it api bash
down:
	docker compose down -v
makemigrations:
	docker compose run --rm api python3 manage.py makemigrations
migrate:
	docker compose run --rm api python3 manage.py migrate
collectstatic:
	docker compose run --rm api python3 manage.py collectstatic --no-input
superuser:
	docker compose run --rm api python3 manage.py createsuperuser
