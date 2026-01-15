import os
from dotenv import load_dotenv
from flask import Flask, jsonify
from flask.typing import ResponseReturnValue
from flask_cors import CORS
from werkzeug.middleware.proxy_fix import ProxyFix

# Blueprints
from bin.blueprints import api_blueprint, img_assets_blueprint, react_blueprint

# Core services
from modules.application.application_service import ApplicationService
from modules.application.errors import AppError, WorkerClientConnectionError
from modules.application.workers.health_check_worker import HealthCheckWorker
from modules.config.config_service import ConfigService
from modules.logger.logger import Logger
from modules.logger.logger_manager import LoggerManager

# REST APIs
from modules.authentication.rest_api.authentication_rest_api_server import AuthenticationRestApiServer
from modules.account.rest_api.account_rest_api_server import AccountRestApiServer
from modules.task.rest_api.task_rest_api_server import TaskRestApiServer
from modules.comments.rest_api.comments_rest_api_server import CommentsRestApiServer

# Bootstrap
from scripts.bootstrap_app import BootstrapApp


# Load environment variables
load_dotenv()


# -----------------------
# Create Flask App
# -----------------------

app = Flask(
    __name__,
    static_folder="src/apps/assets",     # where your assets actually live
    static_url_path="/assets"            # how browser accesses them
)

CORS(app, resources={r"/*": {"origins": "http://localhost:3000"}})


# -----------------------
# Logger
# -----------------------

LoggerManager.mount_logger()


# -----------------------
# Bootstrap
# -----------------------

BootstrapApp().run()


# -----------------------
# Temporal (optional)
# -----------------------

if os.getenv("ENABLE_TEMPORAL", "false").lower() == "true":
    try:
        ApplicationService.connect_temporal_server()

        ApplicationService.schedule_worker_as_cron(
            cls=HealthCheckWorker,
            cron_schedule="*/10 * * * *"
        )

    except WorkerClientConnectionError as e:
        Logger.critical(message=e.message)
else:
    Logger.info(message="Temporal disabled for local development")


# -----------------------
# Proxy Support
# -----------------------

if ConfigService.has_value("is_server_running_behind_proxy") and ConfigService[bool].get_value(
    "is_server_running_behind_proxy"
):
    app.wsgi_app = ProxyFix(app.wsgi_app)  # type: ignore


# -----------------------
# Register REST APIs
# -----------------------

authentication_blueprint = AuthenticationRestApiServer.create()
api_blueprint.register_blueprint(authentication_blueprint)

account_blueprint = AccountRestApiServer.create()
api_blueprint.register_blueprint(account_blueprint)

task_blueprint = TaskRestApiServer.create()
api_blueprint.register_blueprint(task_blueprint)

comments_blueprint = CommentsRestApiServer.create()
api_blueprint.register_blueprint(comments_blueprint)

app.register_blueprint(api_blueprint)


# -----------------------
# Frontend & Assets
# -----------------------

# Your existing blueprints
app.register_blueprint(img_assets_blueprint)
app.register_blueprint(react_blueprint)


# -----------------------
# Error Handling
# -----------------------

@app.errorhandler(AppError)
def handle_error(exc: AppError) -> ResponseReturnValue:
    return jsonify({"message": exc.message, "code": exc.code}), exc.http_code or 500


# -----------------------
# Run Server
# -----------------------

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
