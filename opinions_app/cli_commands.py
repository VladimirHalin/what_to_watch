import csv

from . import app, db
from .models import Opinion


@app.cli.command('load_opinions')
def load_opinions_command():
    """Загрузка мнений в базу данных из CSV."""
    with open('opinions.csv', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        counter = 0
        for row in reader:
            db.session.add(Opinion(**row))
            counter += 1
    db.session.commit()
    print(f'Загружено мнений: {counter}')
