"""
Package: service
Package for the application models and service routes
"""
from flask import Flask

app = Flask(__name__)

# This must be imported after the Flask app is created
from service import routes  # pylint: disable=wrong-import-position
from service.common import log_handlers  # pylint: disable=wrong-import-position

# Set up logging for production
log_handlers.init_logging(app, "gunicorn.error")

app.logger.info(70 * "*")
app.logger.info("  S E R V I C E   R U N N I N G  ".center(70, "*"))
app.logger.info(70 * "*")

# If an unhandled exception occurs, log it
@app.errorhandler(Exception)
def request_error(error):
    """Handles uncaught exceptions"""
    app.logger.error(error)
    return {"error": str(error)}, 500
