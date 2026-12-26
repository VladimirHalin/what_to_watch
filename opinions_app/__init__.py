from flask import Flask
from flask_sqlalchemy import SQLAlchemy

import settings

app = Flask(__name__)
app.config.from_object(settings.Config)
db = SQLAlchemy(app)

from . import views, models, error_handlers, cli_commands
