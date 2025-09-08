from flask import Flask

from tests.test_app import *

app = Flask(__name__)

app.run()