import json
import os
from typing import Union

from flask import Blueprint, send_from_directory
from werkzeug.wrappers import Response

# Base project root
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))

# -----------------------------
# React build (for production)
# -----------------------------
REACT_PUBLIC_DIR = os.path.join(BASE_DIR, "dist/public")

MISSING_STATIC_ROOT_ERR_MESSAGE = "Unable to resolve react root path"

react_blueprint = Blueprint(
    "react",
    __name__,
    static_folder=REACT_PUBLIC_DIR,
    url_prefix="/"
)


@react_blueprint.route("/", defaults={"path": ""})
@react_blueprint.route("/<path:path>")
def serve_react_home(path: Union[os.PathLike, str]) -> Response:
    assert react_blueprint.static_folder, MISSING_STATIC_ROOT_ERR_MESSAGE
    return send_from_directory(react_blueprint.static_folder, "index.html")


@react_blueprint.route("/index.bundle.js")
def serve_js_bundle() -> Response:
    assert react_blueprint.static_folder, MISSING_STATIC_ROOT_ERR_MESSAGE
    return send_from_directory(react_blueprint.static_folder, "index.bundle.js")


@react_blueprint.route("/style.css")
def serve_css() -> Response:
    assert react_blueprint.static_folder, MISSING_STATIC_ROOT_ERR_MESSAGE
    return send_from_directory(react_blueprint.static_folder, "style.css")


# -----------------------------
# Static assets (DEV MODE)
# Serve from src/assets/img
# -----------------------------
ASSETS_IMG_DIR = os.path.join(BASE_DIR, "src/assets/img")

img_assets_blueprint = Blueprint(
    "image_assets",
    __name__,
    static_folder=ASSETS_IMG_DIR,
    url_prefix="/assets"
)


@img_assets_blueprint.route("/img/<path:filename>")
def serve_static_images(filename: Union[os.PathLike, str]) -> Response:
    return send_from_directory(img_assets_blueprint.static_folder, filename)


# -----------------------------
# API root
# -----------------------------
api_blueprint = Blueprint("api", __name__, url_prefix="/api")


@api_blueprint.route("/")
def serve_api_home() -> Response:
    message = {"msg": "Start your development..."}
    return Response(json.dumps(message), status=200, mimetype="application/json")
