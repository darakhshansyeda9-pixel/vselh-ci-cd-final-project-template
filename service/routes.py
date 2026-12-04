"""
Service Routes

Routes for the Counter Service
"""
from flask import jsonify, abort
from werkzeug.exceptions import HTTPException
from service import app
from service.common import status

COUNTER = {}


######################################################################
# GET INDEX
######################################################################
@app.route("/")
def index():
    """Root URL response"""
    return (
        jsonify(
            name="Counter REST API Service",
            version="1.0",
            paths=["/counters", "/counters/<name>"],
        ),
        status.HTTP_200_OK,
    )


######################################################################
# List counters
######################################################################
@app.route("/counters", methods=["GET"])
def list_counters():
    """Lists all counters"""
    app.logger.info("Request to list all counters...")
    counters = [
        dict(name=count[0], counter=count[1]) for count in COUNTER.items()
    ]
    return jsonify(counters), status.HTTP_200_OK


######################################################################
# Create counters
######################################################################
@app.route("/counters/<name>", methods=["POST"])
def create_counters(name):
    """Creates a new counter"""
    app.logger.info("Request to Create counter: %s...", name)
    if name in COUNTER:
        return abort(
            status.HTTP_409_CONFLICT, f"Counter {name} already exists"
        )
    COUNTER[name] = 0
    location_url = f"/counters/{name}"
    return (
        jsonify(name=name, counter=COUNTER[name]),
        status.HTTP_201_CREATED,
        {"Location": location_url},
    )


######################################################################
# Read counters
######################################################################
@app.route("/counters/<name>", methods=["GET"])
def read_counters(name):
    """Reads a counter"""
    app.logger.info("Request to Read counter: %s...", name)
    if name not in COUNTER:
        return abort(
            status.HTTP_404_NOT_FOUND, f"Counter {name} does not exist"
        )
    return jsonify(name=name, counter=COUNTER[name]), status.HTTP_200_OK


######################################################################
# Update counters
######################################################################
@app.route("/counters/<name>", methods=["PUT"])
def update_counters(name):
    """Updates a counter"""
    app.logger.info("Request to Update counter: %s...", name)
    if name not in COUNTER:
        return abort(
            status.HTTP_404_NOT_FOUND, f"Counter {name} does not exist"
        )
    COUNTER[name] += 1
    return jsonify(name=name, counter=COUNTER[name]), status.HTTP_200_OK


######################################################################
# Delete counters
######################################################################
@app.route("/counters/<name>", methods=["DELETE"])
def delete_counters(name):
    """Deletes a counter"""
    app.logger.info("Request to Delete counter: %s...", name)
    COUNTER.pop(name, None)
    return "", status.HTTP_204_NO_CONTENT


######################################################################
# Health check
######################################################################
@app.route("/health")
def health():
    """Health check endpoint"""
    return jsonify(status="OK"), status.HTTP_200_OK


######################################################################
# Reset counters (used by tests)
######################################################################
def reset_counters():
    """Removes all counters while testing"""
    if app.testing:
        COUNTER.clear()


######################################################################
# Keep the real status code for HTTP errors
######################################################################
@app.errorhandler(HTTPException)
def http_error(error):
    """Returns HTTP errors such as 404 and 409 as JSON"""
    return jsonify(error=error.name, message=error.description), error.code
