from flask_restful import Resource
from flask import request
from flask_security import roles_required, auth_required
from models import db, Subject

class SubjectList(Resource):
    @auth_required('token')
    def get(self):
        subjects = Subject.query.all()
        return [
            {
                "sub_id": s.sub_id,
                "sub_name": s.sub_name,
                "sub_about": s.sub_about
            } for s in subjects
        ], 200

    @roles_required('admin')
    def post(self):
        data = request.get_json()
        sub_name = data.get('sub_name')
        sub_about = data.get('sub_about')
        if not sub_name or not sub_about:
            return {"message": "sub_name and sub_about are required."}, 400

        existing_subject = Subject.query.filter_by(sub_name=sub_name, sub_about=sub_about).first()
        existing_sub_only = Subject.query.filter_by(sub_name=sub_name).first()

        if existing_sub_only:
            if existing_subject:
                return {"message": "Subject with this NAME and DESC already exists."}, 409
            return {"message": "Subject with this NAME already exists"}, 409

        subject = Subject(sub_name=sub_name, sub_about=sub_about)
        db.session.add(subject)
        db.session.commit()
        return {
            "message": "Subject created",
            "subject": {
                "sub_id": subject.sub_id,
                "sub_name": subject.sub_name,
                "sub_about": subject.sub_about
            }
        }, 201

class SubjectDetail(Resource):
    @auth_required('token')
    def get(self, sub_id):
        subject = Subject.query.get(sub_id)
        if not subject:
            return {"message": "Subject not found"}, 404
        return {
            "sub_id": subject.sub_id,
            "sub_name": subject.sub_name,
            "sub_about": subject.sub_about
        }, 200

    @roles_required('admin')
    def put(self, sub_id):
        subject = Subject.query.get(sub_id)
        if not subject:
            return {"message": "Subject not found"}, 404
        data = request.get_json()
        sub_name = data.get('sub_name')
        sub_about = data.get('sub_about')
        if not sub_name or not sub_about:
            return {"message": "sub_name and sub_about are required."}, 400
        subject.sub_name = sub_name
        subject.sub_about = sub_about
        db.session.commit()
        return {
            "message": "Subject updated",
            "subject": {
                "sub_id": subject.sub_id,
                "sub_name": subject.sub_name,
                "sub_about": subject.sub_about
            }
        }, 200

    @roles_required('admin')
    def delete(self, sub_id):
        subject = Subject.query.get(sub_id)
        if not subject:
            return {"message": "Subject not found"}, 404
        db.session.delete(subject)
        db.session.commit()
        return {"message": "Subject deleted"}, 200
