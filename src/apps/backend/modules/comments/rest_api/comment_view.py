from flask import request, jsonify
from flask.views import MethodView
from modules.authentication.rest_api.access_auth_middleware import access_auth_middleware
from ..comment_service import CommentService

class CommentView(MethodView):

    @access_auth_middleware
    def post(self, task_id, account_id):
        data = request.get_json()
        content = data.get("content")

        if not content:
            return {"error": "Content required"}, 400

        comment = CommentService.create(task_id, account_id, content)
        return jsonify(comment.to_dict()), 201

    @access_auth_middleware
    def get(self, task_id, account_id):
        comments = CommentService.get_by_task(task_id)
        return jsonify([c.to_dict() for c in comments]), 200
